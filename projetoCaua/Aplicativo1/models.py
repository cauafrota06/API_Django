from django.db import models

class ModelBase(models.Model):
    id = models.BigAutoField(
        db_column='id',
        null=False,
        primary_key=True,
    )
    created_at =models.DateTimeField(
       db_column='dt_created',
       auto_now_add=True,
       null=True,
    )
    modified_at = models.DateTimeField(
    db_column='dt_modified',
    auto_now=True,
    null=True,
    )
    active = models.BooleanField(
        db_column='cs_active',
        null=False,
        default=True
    )
    class Meta:
        abstract = True
        managed = True

class Product(ModelBase):
    description = models.TextField(
        db_column='description',
        null=False
    )
    quantity = models.IntegerField(
        db_column='quantity',
        null=False,
        default=0
    )

class Client (ModelBase):
    name = models.CharField(
        db_column='name',
        null=False,
        blank=False,
        max_length=70
    )
    age = models.IntegerField(
        db_column='age',
        null=False
    )
    rg = models.CharField(
        db_column='rg',
        null=False,
        max_length=12,
        unique=True
    )
    cpf = models.CharField(
        db_column='cpf',
        max_length=11,
        null=False,
        unique=True
    )

class Employee (ModelBase):
    name = models.CharField(
        db_column='name',
        max_length=70,
        blank=False,
        null=False,
    )
    registraction = models.CharField(
        db_column='registraction',
        max_length=15,
        blank=False,
        null=False,
    )
class Sale(ModelBase):
    product = models.ForeignKey(
        Product,
        db_column='id_product',
        null=False,
        on_delete=models.DO_NOTHING
    )
    client = models.ForeignKey(
        Client,
        db_column='id_client',
        null=False,
        on_delete=models.DO_NOTHING
    )
    employee = models.ForeignKey(
        Employee,
        db_column='id_employee',
        null=False,
        on_delete=models.DO_NOTHING
    )
    nrf = models.CharField(
        db_column='tx_nrf',
        null=False,
        max_length=255
    )