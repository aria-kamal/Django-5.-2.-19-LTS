from django import forms


class ContactForm(forms.Form):
    nama_lengkap = forms.CharField(
        label='Nama Lengkap',
        max_length=100,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama lengkap anda',
            }
        ),
    )
    jenis_kelamin = forms.ChoiceField(
        label='Jenis Kelamin',
        widget=forms.RadioSelect(
            attrs={
                'class': 'check',
            }
        ),
        choices=[
            ('P', 'Pria'),
            ('W', 'Wanita'),
        ],
    )
    tanggal_lahir = forms.DateField(
        label='Tanggal Lahir',
        widget=forms.SelectDateWidget(
            attrs={
                'class': 'form-select w-auto',
            },
            years=range(1945, 2027, 1),
        ),
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Isi dengan email anda',
            }
        ),
    )
    alamat = forms.CharField(
        label='Alamat',
        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Masukkan alamat lengkap anda',
            }
        ),
    )
    agree = forms.BooleanField(
        label='Saya setuju dengan syarat & ketentuan',
        widget=forms.CheckboxInput(
            attrs={
                'class': 'check',
            }
        ),
    )