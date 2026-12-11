from django import forms

class ContactForm(forms.Form):
	nama_lengkap = forms.CharField(max_length=5)
	JENIS_KELAMIN = (
		('P','Pria'),
		('W', 'Wanita'),
		)

	gender = forms.ChoiceField(
		widget = forms.RadioSelect,
		choices = JENIS_KELAMIN)

	TAHUN = range(1945,2027,1)
	tanggal_lahir = forms.DateField(
		widget = forms.SelectDateWidget(years=TAHUN)
		)

	email = forms.EmailField(label='Alamat Email')
	alamat = forms.CharField(
		widget = forms.Textarea,
		max_length = 100, 
		required=False)

	kode_pos = forms.IntegerField(required=False)
	kota = forms.CharField(required=False)
	provinsi = forms.CharField(required=False)
	agree = forms.BooleanField()