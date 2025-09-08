def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage
    
    Returns:
        float: The final price after discount (if applicable) or original price
    """
    if discount_percent >= 20:
        # Apply discount if it's 20% or higher
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # Return original price if discount is less than 20%
        return price


# Main program
if __name__ == "__main__":
    # Prompt user for original price
    try:
        original_price = float(input("Enter the original price of the item: $"))
        
        # Prompt user for discount percentage
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Calculate final price using the function
        final_price = calculate_discount(original_price, discount_percentage)
        
        # Print the result
        if discount_percentage >= 20:
            print(f"Final price after applying {discount_percentage}% discount: ${final_price:.2f}")
        else:
            print(f"No discount applied (discount must be 20% or higher). Original price: ${final_price:.2f}")
            
    except ValueError:
        print("Please enter valid numeric values for price and discount percentage.")
