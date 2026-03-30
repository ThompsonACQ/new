from django.db import models
from django.core.validators import MinValueValidator
from django.db.models.signals import m2m_changed
from django.dispatch import receiver

# Create your models here.
from menu.models import MenuItem

class Order(models.Model):
    items = models.ManyToManyField(MenuItem, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    total_price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00, validators=[MinValueValidator(0.0)])

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.pk if self.pk else 'New'}"

@receiver(m2m_changed, sender=Order.items.through)
def update_order_total(sender, instance, action, **kwargs):
    """Automatically update total_price when items are added or removed."""
    if action in ["post_add", "post_remove", "post_clear"]:
        total = sum(item.price for item in instance.items.all())
        Order.objects.filter(pk=instance.pk).update(total_price=total)
