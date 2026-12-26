import joblib

category_model = joblib.load("outputs/ticket_classifier.pkl")
priority_model = joblib.load("outputs/priority_classifier.pkl")

ticket = input("Enter ticket description: ")

category = category_model.predict([ticket])[0]
priority = priority_model.predict([ticket])[0]

print("\nTicket Category:", category)
print("Ticket Priority:", priority)