from django.db import models


class TimeStampedModel(models.Model):
	"""
	Abstract base model that provides created_at and updated_at.
	"""
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		abstract = True


class BaseModel(TimeStampedModel):
	"""Common fields and soft-delete behavior for all models."""
	is_active = models.BooleanField(default=True)
	is_deleted = models.BooleanField(default=False)

	class Meta:
		abstract = True

	def delete(self, using=None, keep_parents=False):
		self.is_deleted = True
		self.save(update_fields=["is_deleted", "updated_at"])
