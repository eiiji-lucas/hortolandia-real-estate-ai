from app.services import load_properties_df
from app.analytics.opportunity import find_opportunities
from app.notifications.telegram_alert import send_telegram_message
from app.notifications.email_alert import send_email

if __name__ == "__main__":
    df = load_properties_df()
    opps = find_opportunities(df, threshold=0.18)

    if opps.empty:
        print("Nenhuma oportunidade encontrada.")
    else:
        top = opps.head(10)
        message = "🏠 OPORTUNIDADES ENCONTRADAS\n\n"

        for _, row in top.iterrows():
            message += (
                f"- {row['title']} | {row['neighborhood']} | "
                f"R$ {row['price']:,.0f} | desconto: {row['discount_pct']:.1%}\n"
            )

        print(message)
        send_email("Oportunidades Imobiliárias", message)
        send_telegram_message(message)