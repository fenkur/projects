"""CCNA Flashcards - Stage 1: a single-file command-line app.

Run:  python3 flashcards.py
"""
import json
import random
from dataclasses import dataclass, asdict
from pathlib import Path

DATA_FILE = Path(__file__).with_name("cards.json")


@dataclass
class Card:
    question: str
    answer: str
    topic: str = "general"   # e.g. "subnetting", "OSPF", "VLANs"


# ---------- Persistence ----------

def load_cards() -> list[Card]:
    if not DATA_FILE.exists():
        return []
    raw = json.loads(DATA_FILE.read_text())
    return [Card(**item) for item in raw]


def save_cards(cards: list[Card]) -> None:
    DATA_FILE.write_text(json.dumps([asdict(c) for c in cards], indent=2))


# ---------- Quiz logic ----------

def is_correct(user_answer: str, expected: str) -> bool:
    """Decide whether the user's answer matches the card's answer.

    TODO(you): implement this. See the notes in the chat for trade-offs.
    """
    raise NotImplementedError


def quiz(cards: list[Card]) -> None:
    if not cards:
        print("No cards yet - add some first.")
        return
    deck = cards[:]
    random.shuffle(deck)
    score = 0
    for card in deck:
        print(f"\n[{card.topic}] {card.question}")
        guess = input("> ")
        if is_correct(guess, card.answer):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Answer: {card.answer}")
    print(f"\nScore: {score}/{len(deck)}")


# ---------- CLI menu ----------

def list_cards(cards: list[Card]) -> None:
    if not cards:
        print("(no cards)")
    for i, c in enumerate(cards, start=1):
        print(f"{i}. [{c.topic}] {c.question} -> {c.answer}")


def main() -> None:
    cards = load_cards()
    while True:
        print("\n1) Add  2) List  3) Delete  4) Quiz  5) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            q = input("Question: ").strip()
            a = input("Answer: ").strip()
            t = input("Topic [general]: ").strip() or "general"
            cards.append(Card(q, a, t))
            save_cards(cards)
        elif choice == "2":
            list_cards(cards)
        elif choice == "3":
            list_cards(cards)
            idx = input("Number to delete: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(cards):
                removed = cards.pop(int(idx) - 1)
                save_cards(cards)
                print(f"Deleted: {removed.question}")
            else:
                print("Invalid number.")
        elif choice == "4":
            quiz(cards)
        elif choice == "5":
            break


if __name__ == "__main__":
    main()
