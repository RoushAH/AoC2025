class Reader:
    def __init__(self, filename):
        self.filename = filename
        with open(filename, 'r') as f:
            self.file = f

