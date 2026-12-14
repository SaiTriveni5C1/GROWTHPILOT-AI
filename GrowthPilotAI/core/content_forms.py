
from django import forms


class ContentMarketingForm(forms.Form):

    business_name = forms.CharField(
        max_length=100,
        label="Business Name"
    )

    product = forms.CharField(
        max_length=150,
        label="Product or Service"
    )

    audience = forms.CharField(
        max_length=150,
        label="Target Audience"
    )

    platform = forms.ChoiceField(
        choices=[
            ('Instagram', 'Instagram'),
            ('Facebook', 'Facebook'),
            ('LinkedIn', 'LinkedIn'),
            ('X', 'X'),
        ],
        label="Social Media Platform"
    )

    tone = forms.ChoiceField(
        choices=[
            ('Professional', 'Professional'),
            ('Friendly', 'Friendly'),
            ('Creative', 'Creative'),
            ('Persuasive', 'Persuasive'),
        ],
        label="Content Tone"
    )

    goal = forms.ChoiceField(
        choices=[
            ('Brand Awareness', 'Brand Awareness'),
            ('Product Promotion', 'Product Promotion'),
            ('Generate Leads', 'Generate Leads'),
            ('Increase Engagement', 'Increase Engagement'),
        ],
        label="Marketing Goal"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })
