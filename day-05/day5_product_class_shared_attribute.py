
# DAY 5: PRODUCT CLASS
# Demonstrating constructors, methods and objects.

class Product:

    # Class attribute: VAT rate is 15%.
    VAT_RATE = 15

    # METHOD 1: Constructor
    def __init__(self, product_code, name, price):

        # Check that the price is not negative.
        if price < 0:
            raise ValueError("Price cannot be negative.")

        # Store the three attributes.
        self.product_code = product_code
        self.name = name
        self.price = price

    # METHOD 2: String representation
    def __str__(self):
        return (f"Product code: {self.product_code}, "
                f"Name: {self.name}, "
                f"Price: R{self.price:.2f}")

    # METHOD 3: Calculate VAT.
    def calc_vat(self):
        vat = self.price * Product.VAT_RATE / 100
        return vat

    # METHOD 4: Calculate price including VAT.
    def price_including_vat(self):
        total_price = self.price + self.calc_vat()
        return total_price

    # METHOD 5: Apply a discount.
    def apply_discount(self, discount):
        
        # Check that discount is between 0 and 100.
        if discount < 0 or discount > 100:
            raise ValueError("Discount must be between 0 and 100.")

        discounted_price = self.price - (self.price * discount / 100)
        return discounted_price


# MAIN FUNCTION
def main():

    # Create two Product objects.
    product1 = Product("P001", "Laptop", 10000)
    product2 = Product("P002", "Keyboard", 500)

    # Display product information.
    print("PRODUCT DETAILS")
    print(product1)
    print(product2)

    # Calculate and display VAT.
    print("\nVAT CALCULATION")
    print(product1.name, "VAT: R", round(product1.calc_vat(), 2))
    print(product2.name, "VAT: R", round(product2.calc_vat(), 2))

    # Display prices including VAT.
    print("\nPRICE INCLUDING VAT")
    print(product1.name, "R", round(product1.price_including_vat(), 2))
    print(product2.name, "R", round(product2.price_including_vat(), 2))

    # Apply a 10% discount.
    print("\nDISCOUNTED PRICES")
    print(product1.name, "R", round(product1.apply_discount(10), 2))
    print(product2.name, "R", round(product2.apply_discount(10), 2))


# TEST: Run the main function.
if __name__ == "__main__":
    main()