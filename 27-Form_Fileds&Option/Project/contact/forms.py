from django import forms

class ContactForm(forms.Form):
	nama_lengkap = forms.CharField(max_length=5)
	GENDER = (
		('P','Pria'),
		('W', 'Wanita'),

		)

	jenis_kelamin = forms.ChoiceField(choices=GENDER)
	email = forms.EmailField(label='Alamat Email')
	alamat = forms.CharField(required=False)
	kode_pos = forms.IntegerField(required=False)
	kota = forms.CharField(required=False)
	provinsi = forms.CharField(required=False)
	agree = forms.BooleanField()