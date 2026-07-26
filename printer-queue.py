"""
Printer Queue System
---------------------
A simple simulation of a printer's job queue using Python's collections.deque.
Follows FIFO (First In First Out) - the first job added is the first one printed.

Author: Shivani
"""

from collections import deque


class PrintJob:
    """Represents a single print job."""

    def __init__(self, job_id, user_name, pages):
        self.job_id = job_id
        self.user_name = user_name
        self.pages = pages

    def __str__(self):
        return f"Job #{self.job_id} | User: {self.user_name} | Pages: {self.pages}"


class PrinterQueue:
    """Manages the queue of print jobs."""

    def __init__(self):
        self.queue = deque()
        self.next_job_id = 1  # auto-incrementing job ID

    def add_job(self, user_name, pages):
        """Add a new print job to the end of the queue."""
        if pages <= 0:
            print("❌ Number of pages must be greater than 0.")
            return

        job = PrintJob(self.next_job_id, user_name, pages)
        self.queue.append(job)
        print(f"✅ Job added: {job}")
        self.next_job_id += 1

    def print_next_job(self):
        """Remove and 'print' the job at the front of the queue."""
        if not self.queue:
            print("🖨️  Printer queue is empty. Nothing to print.")
            return

        job = self.queue.popleft()
        print(f"🖨️  Printing... {job}")
        print(f"✅ Job #{job.job_id} completed successfully.")

    def view_queue(self):
        """Display all jobs currently in the queue."""
        if not self.queue:
            print("📭 Queue is empty.")
            return

        print("\n--- Current Print Queue ---")
        for position, job in enumerate(self.queue, start=1):
            print(f"{position}. {job}")
        print("----------------------------\n")

    def cancel_job(self, job_id):
        """Remove a specific job from the queue by its Job ID."""
        for job in self.queue:
            if job.job_id == job_id:
                self.queue.remove(job)
                print(f"🗑️  Job #{job_id} cancelled successfully.")
                return
        print(f"❌ Job #{job_id} not found in queue.")


def print_menu():
    print("""
========= PRINTER QUEUE SYSTEM =========
1. Add Job
2. Print Next Job
3. View Queue
4. Cancel Job
5. Exit
=========================================
""")


def main():
    printer = PrinterQueue()

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            user_name = input("Enter user name: ").strip()
            try:
                pages = int(input("Enter number of pages: ").strip())
            except ValueError:
                print("❌ Please enter a valid number for pages.")
                continue
            printer.add_job(user_name, pages)

        elif choice == "2":
            printer.print_next_job()

        elif choice == "3":
            printer.view_queue()

        elif choice == "4":
            try:
                job_id = int(input("Enter Job ID to cancel: ").strip())
            except ValueError:
                print("❌ Please enter a valid Job ID.")
                continue
            printer.cancel_job(job_id)

        elif choice == "5":
            print("👋 Exiting Printer Queue System. Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select between 1-5.")


if __name__ == "__main__":
    main()