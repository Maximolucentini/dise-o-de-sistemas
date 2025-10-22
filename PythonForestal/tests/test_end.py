import os
import sys
import subprocess
from pathlib import Path

def find_project_root(start: Path) -> Path:
    """Sube directorios hasta encontrar uno que tenga main.py y python_forestacion/."""
    for p in [start, *start.parents]:
        if (p / "main.py").exists() and (p / "python_forestacion").is_dir():
            return p
    return start

THIS_FILE = Path(__file__).resolve()
ROOT = find_project_root(THIS_FILE.parent)
DATA_DIR = ROOT / "data"
DAT_FILE = DATA_DIR / "Juan Perez.dat"


if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def run_main_and_capture(timeout=90):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "UTF-8"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
    return proc.returncode, proc.stdout, proc.stderr


class TestProyectoForestal:

    def test_integration_main_end_to_end(self):
        DATA_DIR.mkdir(exist_ok=True)
        if DAT_FILE.exists():
            DAT_FILE.unlink()

        code, out, err = run_main_and_capture(timeout=120)

        assert code == 0, f"main.py devolvió código {code}\nSTDOUT:\n{out}\nSTDERR:\n{err}"
        assert "Traceback" not in out and "Traceback" not in err, f"Se detectó Traceback\nSTDOUT:\n{out}\nSTDERR:\n{err}"

        # Prints que grepea la rúbrica n8n
        assert "[FACTORY]" in out
        assert "[SINGLETON]" in out
        assert "[STRATEGY]" in out
        assert "[OBSERVER]" in out

        # Flujo esperado
        assert "REGISTRO FORESTAL" in out
        assert "Listado de Cultivos plantados" in out
        assert "Fumigando plantacion con:" in out
        assert "COSECHANDO" in out and "Contenido de la caja:" in out
        assert "Riego automatico corriendo" in out
        assert "Deteniendo sensores y control" in out
        assert "EJEMPLO COMPLETADO EXITOSAMENTE" in out

        # Archivo persistido
        assert DAT_FILE.exists(), f"No se encontró {DAT_FILE}"

    def test_singleton_registry_is_single_instance(self):
        
        
        from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
       
        a = CultivoServiceRegistry.get_instance()
        b = CultivoServiceRegistry.get_instance()
        assert a is b, "CultivoServiceRegistry no se comporta como Singleton"

