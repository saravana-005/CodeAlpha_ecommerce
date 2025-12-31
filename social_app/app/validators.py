from django.core.exceptions import ValidationError

ALLOWED_EXTENSIONS = ['jpg','jpeg','mp3','mp4','png']

def validate_story(file):
    ext = file.name.split('.').lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValidationError('upload valid post only!!!')