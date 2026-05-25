from __future__ import annotations

import argparse
import importlib.metadata

from noms import pantry


def _cmd_plan(args: argparse.Namespace) -> None:
    from noms.chef import suggest_recipes

    if args.ingredients:
        available = {i.strip().lower() for i in args.ingredients}
    else:
        available = pantry.get_all()

    if not available:
        print("No ingredients found. Use -i to specify ingredients or add them to your pantry.")
        return

    print(f"Asking the chef to plan recipes with {len(available)} ingredient(s)...\n")
    print(suggest_recipes(available))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Meal suggestions from your pantry ingredients.",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"noms {importlib.metadata.version('noms')}",
        help="Show version and exit",
    )
    parser.add_argument(
        "-a",
        "--add",
        nargs="+",
        metavar="INGREDIENT",
        help="Add ingredients to your pantry",
    )
    parser.add_argument(
        "-r",
        "--remove",
        nargs="+",
        metavar="INGREDIENT",
        help="Remove ingredients from your pantry",
    )
    parser.add_argument(
        "-p",
        "--pantry",
        action="store_true",
        help="List all ingredients currently in your pantry",
    )
    parser.add_argument(
        "--clear",
        action="store_true",
        help="Remove all ingredients from your pantry",
    )

    subparsers = parser.add_subparsers(dest="command")

    plan_parser = subparsers.add_parser(
        "plan",
        help="Ask the AI chef to suggest 3 recipes from your pantry",
    )
    plan_parser.add_argument(
        "-i",
        "--ingredients",
        nargs="+",
        help="Ingredients to use instead of the pantry",
    )

    args = parser.parse_args()

    if args.add:
        n = pantry.add(args.add)
        print(f"Added {n} ingredient(s) to your pantry.")
        return

    if args.remove:
        n = pantry.remove(args.remove)
        print(f"Removed {n} ingredient(s) from your pantry.")
        return

    if args.pantry:
        items = pantry.get_all()
        if items:
            print(f"Pantry ({len(items)} ingredient(s)):\n")
            for item in sorted(items):
                print(f"  {item}")
        else:
            print("Pantry is empty. Use --add to add ingredients.")
        return

    if args.clear:
        n = pantry.clear()
        print(f"Cleared {n} ingredient(s) from your pantry.")
        return

    if args.command == "plan":
        _cmd_plan(args)
    else:
        parser.print_help()
