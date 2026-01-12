"""Mixins for common functionality."""


class TimestampMixin:
    """Mixin to add timestamp fields to serializers."""
    pass


class AuditMixin:
    """Mixin for audit logging."""
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)
