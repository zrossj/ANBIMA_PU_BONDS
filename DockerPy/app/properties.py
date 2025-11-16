from jproperties import Properties

# A class that implements the use of jproperties and load the configuration file.
class AppProperties:
        

    def __init__(self):
    
        self.p = Properties()
        self._read_from_file('application.properties')
        

    def _read_from_file(self, path):

        with open(path, 'rb') as f:
            self.p.load(f)


