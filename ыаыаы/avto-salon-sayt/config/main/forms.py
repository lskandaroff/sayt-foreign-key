from django import forms
from django.forms import ModelForm
from .models import Product


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        labels = {
            'name': 'Название',
            'slug': 'Slug (URL)',
            'description': 'Описание',
            'price': 'Цена',
            'image': 'Фото автомобиля',
            'stock': 'Количество',
            'is_active': 'Активен / в наличии',
        }
        error_messages = {
            'price': {
                'max_digits': 'Ты сын Илона Маска или че?',
                'max_whole_digits': 'Ты сын Илона Маска или че?',
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'form-check-input')
            else:
                existing_classes = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{existing_classes} form-control'.strip()

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and len(name) > 10:
            raise forms.ValidationError('Это просто товар а не ник в игре 10 букв максимум')
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description')
        if description and len(description) > 20:
            raise forms.ValidationError('Куда полетел максимум 20 букв не стих пишешь')
        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price > 80000:
            raise forms.ValidationError('Ты сын Илона Маска или че?')
        return price