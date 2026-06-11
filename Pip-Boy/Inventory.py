import pygame

inventory = []

def show_inventory():
    print("Your Inventory:")
    if not inventory:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print(f"- {item}")