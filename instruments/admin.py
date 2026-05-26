from django.contrib import admin
from .models import Instrument, Order


@admin.register(Instrument)
class InstrumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'instrument_type', 'price', 'stock')
    list_filter = ('instrument_type',)
    search_fields = ('name', 'description')
    list_editable = ('price', 'stock')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'instrument', 'quantity', 'customer_name', 'customer_email', 'order_date')
    list_filter = ('order_date',)
    search_fields = ('customer_name', 'customer_email')
    readonly_fields = ('order_date',)
