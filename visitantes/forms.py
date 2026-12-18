from django import forms
from django.utils import timezone
from visitantes.models import Visitante


class VisitanteForm(forms.ModelForm):
    class Meta:
        model = Visitante
        fields = (
            'nome_completo',
            'cpf',
            'data_nascimento',
            'numero_casa',
            'placa_veiculo',
        )
        help_texts = {
            'cpf': 'Informe somente os 11 números do CPF, sem pontos ou traços.',
            'data_nascimento': 'Informe no formato DD/MM/AAAA.',
            'placa_veiculo': 'Opcional. Ex.: ABC1234 ou ABC1D23.',
        }
        error_messages = {
            'nome_completo': {
                'required': 'O nome completo do visitante é obrigatório para o registro.',
                'max_length': 'O nome completo pode ter no máximo 194 caracteres.',
            },
            'cpf': {
                'required': 'O CPF do visitante é obrigatório para o registro.',
                'max_length': 'O CPF deve conter no máximo 11 dígitos numéricos.',
            },
            'data_nascimento': {
                'required': 'A data de nascimento do visitante é obrigatória para o registro.',
                'invalid': 'Informe uma data de nascimento válida no formato DD/MM/AAAA.',
            },
            'numero_casa': {
                'required': 'Informe o número da casa a ser visitada.',
                'invalid': 'Informe um número de casa válido.',
                'min_value': 'O número da casa deve ser maior que zero.',
            },
            'placa_veiculo': {
                'max_length': 'A placa do veículo deve ter no máximo 7 caracteres.',
            },
        }

    def clean_nome_completo(self):
        nome = self.cleaned_data.get('nome_completo', '').strip()
        if len(nome) < 3:
            raise forms.ValidationError('Informe o nome completo com pelo menos 3 caracteres.')
        return nome

    def clean_cpf(self):
        cpf = self.cleaned_data.get('cpf', '').strip()
        if not cpf.isdigit() or len(cpf) != 11:
            raise forms.ValidationError('O CPF deve conter exatamente 11 dígitos numéricos (somente números).')
        return cpf

    def clean_data_nascimento(self):
        data_nascimento = self.cleaned_data.get('data_nascimento')
        if data_nascimento and data_nascimento > timezone.localdate():
            raise forms.ValidationError('A data de nascimento não pode ser uma data futura.')
        return data_nascimento

    def clean_numero_casa(self):
        numero_casa = self.cleaned_data.get('numero_casa')
        if numero_casa is not None and numero_casa <= 0:
            raise forms.ValidationError('O número da casa deve ser maior que zero.')
        return numero_casa

    def clean_placa_veiculo(self):
        placa = self.cleaned_data.get('placa_veiculo')
        if placa:
            placa = placa.strip().upper().replace('-', '')
            if len(placa) != 7 or not placa.isalnum():
                raise forms.ValidationError('Informe uma placa válida com 7 caracteres alfanuméricos (ex.: ABC1234 ou ABC1D23).')
        return placa or None