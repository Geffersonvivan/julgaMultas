import mercadopago
sdk = mercadopago.SDK("APP_USR-7609649349925403-022422-2216c80bdf86d7bd7174409c618cf470-3225133655")
preference_data = {
    "items": [
        {
            "title": "JULGAMULTAS/SC Básico (40 Pareceres)",
            "description": "Créditos de sistema",
            "quantity": 1,
            "currency_id": "BRL",
            "unit_price": 720.0
        }
    ],
    "back_urls": {
        "success": "https://julgamultassc.com.br/planos/?success=1",
        "failure": "https://julgamultassc.com.br/planos/?failure=1",
        "pending": "https://julgamultassc.com.br/planos/?pending=1"
    },
    "external_reference": "1"
}
res = sdk.preference().create(preference_data)
print(res)
