from agent.generate_offer import generate_offer_letter_for

if __name__ == "__main__":
    name = "Daniel YOung"  # Replace with any name from your Employee_List.csv
    offer_letter = generate_offer_letter_for(name)
    print("\n📄 Generated Offer Letter:\n")
    print(offer_letter)
