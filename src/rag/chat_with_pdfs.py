"""Chat con PDFs"""
import sys
from src.rag.pipeline_rag import RAGPipeline
from pathlib import Path
from pypdf import PdfReader
from rich.console import Console
from dotenv import load_dotenv

load_dotenv()
console = Console()


class PDFProcessor:
    """Leer PDFs y devolver texto"""

    @staticmethod
    def extract_text(pdf_path: Path) -> str:
        """Extrae el texto de un PDF"""
        try:
            reader = PdfReader(str(pdf_path))
            pages_text = []

            for page_number, page in enumerate(reader.pages, 1):
                page_text = page.extract_text()

                if page_text and page_text.strip():
                    pages_text.append(f"[Página {page_number}]\n{page_text}")

            return "\n\n".join(pages_text)

        except Exception as e:
            console.print(f"[red]Error leyendo {pdf_path.name}: {e}[/red]")
            return ""

    @staticmethod
    def get_pdfs(folder: Path) -> list[Path]:
        """Extraer la lista de archivos de una carpeta"""
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)

        return list(folder.glob("*.pdf"))


class IndexRegistry:
    """Clase para registrar pdf indexados"""

    def __init__(self, registry_path: Path):
        self.path = registry_path
        self.registry: dict[str, int] = {}
        self._load()

    def _load(self) -> None:
        """De archivo a memoria"""
        if not self.path.exists():
            return

        with open(self.path, "r") as file:
            for line in file.read().splitlines():
                if not line.strip():
                    continue

                parts = line.rsplit(":", 1)  # manual.pdf:204700

                if len(parts) == 2:
                    name, size = parts
                    self.registry[name] = int(size)

    def save(self) -> None:
        """De memoria a archivo"""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w") as file:
            for name, size in self.registry.items():
                file.write(f"{name}:{size}\n")  # manual.pdf:204700

    def is_indexed(self, pdf_path: Path) -> bool:
        """Comprobar si está indexado"""
        if pdf_path.name not in self.registry:
            return False

        current_size = pdf_path.stat().st_size
        return self.registry[pdf_path.name] == current_size

    def mark_indexed(self, pdf_path: Path) -> None:
        """Marcar como indexado"""
        self.registry[pdf_path.name] = pdf_path.stat().st_size

    # registry.indexed_names() registry.indexed_names
    @property
    def indexed_names(self) -> list[str]:
        """Obtener registros"""
        return sorted(self.registry.keys())

    @property
    def count(self) -> int:
        """Contar registros"""
        return len(self.registry)


class ChatWithPDFs:

    def __init__(self, pdf_folder: str = "data/files/pdfs"):
        self.pdf_folder = Path(pdf_folder)
        self.processor = PDFProcessor()
        self.registry = IndexRegistry(Path("data/pdfs_indexados.txt"))

        self.rag = RAGPipeline(
            collection_name="mis_pdfs",
            db_path="./data/chromadb_pdfs"
        )
