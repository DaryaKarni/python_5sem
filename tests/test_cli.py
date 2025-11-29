import builtins
import io
import pytest

from lab.main import menu


def test_cli_add_and_exit(monkeypatch):
    
    inputs = iter([
        "4",  
        "10",  
        "Test User", 
        "90", "80", "",  
        "3", 
        "0"  
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr("sys.exit", lambda _: (_ for _ in ()).throw(SystemExit))
    
    with pytest.raises(SystemExit):
        menu()
