
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=14, unique=True)
    phone = models.CharField(max_length=20, unique=True)

    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    is_delivery = models.BooleanField(default=False)
    is_establishment_owner = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'cpf']

    def __str__(self):
        return self.email

class Friend(models.Model):
    user = models.ForeignKey(User, related_name='friends', on_delete=models.CASCADE)
    friend = models.ForeignKey(User, related_name='friends_with', on_delete=models.CASCADE)

    share_location = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


class EstablishmentType(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='establishment_types/')

    def __str__(self):
        return self.name

class Establishment(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=150)
    description = models.TextField()

    cnpj = models.CharField(max_length=18, unique=True, null=True, blank=True)
    cpf = models.CharField(max_length=14, null=True, blank=True)

    type = models.ForeignKey(EstablishmentType, on_delete=models.PROTECT)

    avatar = models.ImageField(upload_to='establishments/')

    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)

    is_active = models.BooleanField(default=True)
    is_open = models.BooleanField(default=True)

    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)

    created_at = models.DateTimeField(auto_now_add=True)


class EstablishmentSubscription(models.Model):
    establishment = models.OneToOneField(Establishment, on_delete=models.CASCADE)

    monthly_price = models.DecimalField(max_digits=10, decimal_places=2, default=100)
    is_active = models.BooleanField(default=True)

    last_payment = models.DateTimeField(null=True, blank=True)
    next_payment = models.DateTimeField()

class ProductCategory(models.Model):
    establishment = models.ForeignKey(Establishment, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    establishment = models.ForeignKey(Establishment, on_delete=models.CASCADE)
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)

    name = models.CharField(max_length=150)
    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()

    image = models.ImageField(upload_to='products/', null=True, blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Order(models.Model):
    STATUS = (
        ('pending', 'Pendente'),
        ('paid', 'Pago'),
        ('preparing', 'Preparando'),
        ('on_delivery', 'Saiu para entrega'),
        ('delivered', 'Entregue'),
        ('canceled', 'Cancelado'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    establishment = models.ForeignKey(Establishment, on_delete=models.CASCADE)

    status = models.CharField(max_length=20, choices=STATUS, default='pending')

    total_products = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)

    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)


class Delivery(models.Model):
    VEHICLE = (
        ('bike', 'Bicicleta'),
        ('motorcycle', 'Moto'),
        ('car', 'Carro'),
    )

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    delivery_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    vehicle_type = models.CharField(max_length=20, choices=VEHICLE)

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    delivery_price = models.DecimalField(max_digits=10, decimal_places=2)
    app_fee = models.DecimalField(max_digits=10, decimal_places=2)  # 10%
    delivery_earning = models.DecimalField(max_digits=10, decimal_places=2)  # 90%

    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)



class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    establishment = models.ForeignKey(Establishment, on_delete=models.CASCADE)
    order = models.OneToOneField(Order, on_delete=models.CASCADE)

    rating = models.PositiveIntegerField()  # 1 a 5
    comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)



class Payment(models.Model):
    METHOD = (
        ('pix', 'Pix'),
        ('credit', 'Crédito'),
        ('debit', 'Débito'),
    )

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    method = models.CharField(max_length=20, choices=METHOD)

    paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)


