from typing import Any
from django.contrib import admin
from . import models
from ecommerce.promotions.tasks import promotion_price,promotion_managmenent

class ProductsOnPromotion(admin.StackedInline):
    model = models.Promotion.products_on_promotion.through
    extra = 4
    raw_id_fields = ['product_inventory_id']


class ProductInventoryList(admin.ModelAdmin):
    model = models.Promotion
    inlines = (ProductsOnPromotion,)
    list_display = ("name", "is_active", "promo_start", "promo_end")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        promotion_price.delay(obj.promo_reduction, obj.id)  # Call the task asynchronously
        promotion_managmenent.delay()
admin.site.register(models.Promotion,ProductInventoryList)   
admin.site.register(models.PromoType)   
admin.site.register(models.Coupon)   