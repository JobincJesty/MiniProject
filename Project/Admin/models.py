from django.db import models

class tbl_district(models.Model):
    district_name = models.CharField(max_length=50)

class tbl_category(models.Model):
    category_name=models.CharField(max_length=50)

class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.EmailField(max_length=50)
    admin_password=models.CharField(max_length=50)

class tbl_tags(models.Model):
    tag_name=models.CharField(max_length=50)
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)