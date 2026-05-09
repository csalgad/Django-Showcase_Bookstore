from django import forms

class CheckoutForm(forms.Form):
    SHIPPING_CHOICES = [
        ('STD', 'Standard Shipping ($5.00)'),
        ('EXP', 'Express Shipping ($15.00)'),
        ('ON', 'Overnight Shipping ($25.00)'),
    ]
    
    # User info
    full_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jane Doe'}))
    address = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '123 Main St...'}))
    
    # Shipping
    shipping_option = forms.ChoiceField(choices=SHIPPING_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
    
    # Mock Credit Card
    card_number = forms.CharField(max_length=16, min_length=16, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '1234567890123456'}))
    expiry_date = forms.CharField(max_length=5, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'MM/YY'}))
    cvv = forms.CharField(max_length=4, min_length=3, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '123'}))

    def clean_card_number(self):
        card_number = self.cleaned_data.get('card_number')
        if not card_number.isdigit():
            raise forms.ValidationError("Card number must contain only digits.")
        return card_number

    def clean_cvv(self):
        cvv = self.cleaned_data.get('cvv')
        if not cvv.isdigit():
            raise forms.ValidationError("CVV must contain only digits.")
        return cvv
