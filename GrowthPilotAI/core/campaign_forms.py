
from django import forms


class CampaignGeneratorForm(forms.Form):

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

    goal = forms.ChoiceField(
        choices=[
            ('Brand Awareness', 'Brand Awareness'),
            ('Lead Generation', 'Lead Generation'),
            ('Sales', 'Increase Sales'),
            ('Engagement', 'Increase Engagement'),
        ],
        label="Campaign Goal"
    )

    budget = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=1,
        label="Campaign Budget (₹)"
    )

    duration = forms.IntegerField(
        min_value=1,
        max_value=365,
        label="Campaign Duration (Days)"
    )

    platform = forms.ChoiceField(
        choices=[
            ('Instagram', 'Instagram'),
            ('Facebook', 'Facebook'),
            ('LinkedIn', 'LinkedIn'),
            ('Multiple Platforms', 'Multiple Platforms'),
        ],
        label="Marketing Platform"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })
