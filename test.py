import phactrize

def main():
    formula = "2^3 * 5^7 * 12^2"
    print(phactrize.analyze.analyze_formula(formula))
    return 0

if __name__ == "__main__":
    main()
    m = phactrize.game.menu.Menu()
    m.show_menu()