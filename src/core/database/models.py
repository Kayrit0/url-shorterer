from tortoise import fields, Model


class Url(Model):
    id = fields.IntField(primary_key=True)
    long = fields.CharField(max_length=255)
    short = fields.CharField(max_length=255, unique=True)

    class Meta:
        table = "urls"