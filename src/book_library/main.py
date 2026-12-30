from book_library.services import BookService

def display_menu():
    """Display the main application menu."""
    print("============= Mnemosyne: Book Explorer =============")
    print("MENU: ")
    print("1. Search a book")
    print("2. View personal library")
    print("3. Delete a book")
    print("4. Exit")

def get_integer(prompt):
    """Get a valid integer from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def search(service):
    """Search for books and optionally save a result."""

    # accept a title -> run search_books -> iterate through list to display
    # ask to save -> accept index if yes, back to menu if no
    while True:
        title = input("Enter a book title: ").strip()

        if title:
            break

        print("Title cannot be empty. Please try again.")

    search_results = service.search_books(title)        # List of Book objects

    if not search_results:
        print("No books found.")
        return

    for idx, book in enumerate(search_results, start=1):
        print(f"{idx}. {book.get_description()}")

    y_n = input("\nWould you like to save a book? (Y/N): ").strip().upper()

    if y_n == "Y":
        while True:
            book_to_save = get_integer(
                f"Enter the book number (1-{len(search_results)}): "
            )

            if 1 <= book_to_save <= len(search_results):
                service.save_book(book_to_save, search_results)
                break
            else:
                print("Invalid book selection")
            
    elif y_n == "N":
        print("Returning to main menu.")
        
    else:
        print("Invalid entry. Returning to main menu.")


def view_library(service):
    """Display the personal library."""

    library = service.display_books()

    if not library:
        print("Your personal library is empty.")
        return

    print("\n========== Personal Library ==========")
    for book_id, book in library.items():
        print(f"{book_id} | {book.get_description()}")


def delete(service):
    """Delete a book from the personal library."""

    library = service.display_books()

    if not library:
        print("Your personal library is empty.")
        return

    view_library(service)

    book_id = input("Enter the Book ID to delete: ").strip().upper()

    if book_id not in library:
        print("Book ID not found in your library.")
        return

    confirmation = input("Are you sure you want to delete this book? (Y/N): ").strip().upper()

    if confirmation == "Y":
        print(service.delete_book(book_id))
    else:
        print("Deletion cancelled.")



def main():
    """Run the Book Explorer application"""
    service = BookService()

    while True:
        display_menu()

        choice = get_integer("Select an option: ")

        if choice == 1:
            search(service)


        elif choice == 2:
            view_library(service)
            

        elif choice == 3:
            delete(service)
            

        elif choice == 4:
            print("Exiting Book Explorer.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
