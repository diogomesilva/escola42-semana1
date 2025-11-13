import cowsay;

def greeting(name: str = "42") -> None:
    """
    receives a name and prints a greeting
    """
    # seu codigo
    # import cowsay;
    
    cowsay.cow("Hello " + name)

    # cowsay.tux("Hello " + name)