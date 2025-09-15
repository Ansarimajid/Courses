from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import UserManager, AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


# ==========================
# Custom User Manager
# ==========================
class CustomUserManager(UserManager):
    def _create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.password = make_password(password) if password else None
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if not extra_fields["is_staff"] or not extra_fields["is_superuser"]:
            raise ValueError("Superuser must have is_staff=True and is_superuser=True")

        return self._create_user(email, password, **extra_fields)


# ==========================
# Custom User Model
# ==========================
class CustomUser(AbstractUser):
    class UserTypes(models.TextChoices):
        HOD = "1", "HOD"
        STAFF = "2", "Staff"
        STUDENT = "3", "Student"

    class GenderChoices(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"

    username = None  # Remove username, use email instead
    email = models.EmailField(unique=True)
    user_type = models.CharField(
        max_length=1, choices=UserTypes.choices, default=UserTypes.HOD
    )
    gender = models.CharField(max_length=1, choices=GenderChoices.choices)
    profile_pic = models.ImageField(upload_to="profile_pics/", null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    fcm_token = models.TextField(default="")  # For firebase notifications
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip() or self.email


# ==========================
# User Role Models
# ==========================
class Admin(models.Model):
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)


class Staff(models.Model):
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.admin)


class Student(models.Model):
    admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.admin)


# ==========================
# Signals for Auto Profile Creation
# ==========================
@receiver(post_save, sender=CustomUser)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.user_type == CustomUser.UserTypes.HOD:
            Admin.objects.create(admin=instance)
        elif instance.user_type == CustomUser.UserTypes.STAFF:
            Staff.objects.create(admin=instance)
        elif instance.user_type == CustomUser.UserTypes.STUDENT:
            Student.objects.create(admin=instance)
    else:
        # Save related profile if exists
        getattr(instance, instance.get_user_type_display().lower(), None) and getattr(instance, instance.get_user_type_display().lower()).save()
