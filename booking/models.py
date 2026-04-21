from django.db import models


class Users(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(unique=True, max_length=100, blank=True, null=True)
    password = models.CharField(max_length=255, blank=True, null=True)
    role = models.CharField(max_length=5, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'


class Services(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    duration = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'services'


class TimeSlots(models.Model):
    service = models.ForeignKey(
        Services,
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True
    )
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)
    is_available = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'time_slots'


class Appointments(models.Model):
    user = models.ForeignKey(
        Users,
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True
    )
    service = models.ForeignKey(
        Services,
        on_delete=models.DO_NOTHING,
        blank=True,
        null=True
    )
    date = models.DateField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'appointments'
        unique_together = (('service', 'date', 'time'),)