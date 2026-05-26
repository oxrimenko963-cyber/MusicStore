from django.db import models


class Instrument(models.Model):
    INSTRUMENT_TYPES = [
        ('guitar', 'Гітара'),
        ('piano', 'Фортепіано'),
        ('drums', 'Ударні'),
        ('bass', 'Бас-гітара'),
        ('violin', 'Скрипка'),
        ('saxophone', 'Саксофон'),
        ('trumpet', 'Труба'),
        ('flute', 'Флейта'),
        ('other', 'Інше'),
    ]

    name = models.CharField(max_length=255, verbose_name='Назва')
    description = models.TextField(verbose_name='Опис')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Ціна')
    stock = models.IntegerField(verbose_name='Кількість на складі')
    instrument_type = models.CharField(
        max_length=50,
        choices=INSTRUMENT_TYPES,
        verbose_name='Тип інструменту'
    )
    photo = models.ImageField(
        upload_to='instruments/',
        blank=True,
        null=True,
        verbose_name='Фото'
    )

    class Meta:
        verbose_name = 'Інструмент'
        verbose_name_plural = 'Інструменти'

    def __str__(self):
        return f"{self.name} ({self.get_instrument_type_display()}) — {self.price} грн"


class Order(models.Model):
    instrument = models.ForeignKey(
        Instrument,
        on_delete=models.CASCADE,
        verbose_name='Інструмент'
    )
    quantity = models.IntegerField(verbose_name='Кількість')
    customer_name = models.CharField(max_length=255, verbose_name="Ім'я клієнта")
    customer_email = models.EmailField(verbose_name='Електронна пошта клієнта')
    order_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата замовлення')

    class Meta:
        verbose_name = 'Замовлення'
        verbose_name_plural = 'Замовлення'

    def __str__(self):
        return f"Замовлення #{self.pk}: {self.instrument.name} — {self.customer_name}"
