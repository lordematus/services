import uuid

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase

from .forms import CustomUserChangeForm, CustomUserCreationForm


class UserModelTests(TestCase):
    def test_user_primary_key_is_a_persisted_uuid(self):
        user_model = get_user_model()
        user = user_model.objects.create_user(
            username="ada",
            email="ada@example.com",
            password="Riverside-Cobalt-39!",
        )

        self.assertIsInstance(user.pk, uuid.UUID)
        self.assertEqual(user_model.objects.get(pk=user.pk).pk, user.pk)

    def test_admin_forms_use_the_custom_user_model(self):
        user_model = get_user_model()

        self.assertIs(CustomUserCreationForm._meta.model, user_model)
        self.assertIs(CustomUserChangeForm._meta.model, user_model)
        self.assertTrue(admin.site.is_registered(user_model))

    def test_creation_form_saves_a_user_with_a_uuid_primary_key(self):
        form = CustomUserCreationForm(
            data={
                "username": "grace",
                "email": "grace@example.com",
                "password1": "Brisk-Celery-Window-84!",
                "password2": "Brisk-Celery-Window-84!",
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()

        self.assertIsInstance(user.pk, uuid.UUID)
