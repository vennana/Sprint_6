class OrderData:
    BASE_URL = "https://qa-scooter.education-services.ru/"
    ORDER_SETS = [
        {
            "name": "Иван",
            "surname": "Петров",
            "address": "ул. Ленина, д. 10, кв. 5",
            "metro_station": "Бульвар Рокоссовского",
            "phone": "+79991234567",
            "delivery_date": "08.05.2026",
            "rental_period": "сутки",
            "scooter_color": ["black"],
            "comment": "Позвоните за 10 минут"
        },
        {
            "name": "Мария",
            "surname": "Иванова",
            "address": "пр. Мира, д. 25, кв. 12",
            "metro_station": "Сокольники",
            "phone": "+79161112233",
            "delivery_date": "09.05.2026",
            "rental_period": "двое суток",
            "scooter_color": ["grey"],
            "comment": "Домофон не работает, звоните в домофон"
        }
    ]
    
    SUCCESS_MESSAGE = "Заказ оформлен"
    
    @classmethod
    def get_order_data(cls, index=0):
        return cls.ORDER_SETS[index]
    
    @classmethod
    def get_all_order_sets(cls):
        return cls.ORDER_SETS
    
    @classmethod
    def get_success_message(cls):
        return cls.SUCCESS_MESSAGE