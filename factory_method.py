from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, data: str) -> None: 
        pass

class PDFExporter(Exporter):
    def export(self, data: str):
        print(f"PDF Exporting: {data}")

class CSVExporter(Exporter):
    def export(self, data: str):
        print(f"CSV Exporting: {data}")


class ReportGenerator(ABC):

    @abstractmethod
    def create_exporter(self) -> Exporter:
        pass

    def generate(self, data: str):
        exporter = self.create_exporter()
        exporter.export(data)

class PDFReport(ReportGenerator):
    def create_exporter(self) -> Exporter:
        return PDFExporter()
    
class CSVReport(ReportGenerator):
    def create_exporter(self):
        return CSVExporter()
    
r1 = PDFReport()
r1.generate("Sales Data")

r2 = CSVReport()
r2.generate("User Data")