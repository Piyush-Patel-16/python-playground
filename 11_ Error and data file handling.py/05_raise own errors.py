def brew_chai(flavour):
    if flavour not in ['masala', 'ginger', 'cardamom']:
        raise ValueError(f"Flavour '{flavour}' is not available. Choose from 'masala', 'ginger', or 'cardamom'.")
    print(f"Brewing a cup of {flavour} chai!")
    
brew_chai('mint')  # This will raise a ValueError
