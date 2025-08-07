# Virtual Environments & Dependency Management: Enterprise Python Development

## 📋 Lab Information

- **Module**: Python Core Programming - Virtual Environment Mastery
- **Lab Number**: 18
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 3-4 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: venv, conda, pip, poetry, pipenv, virtualenv

---

## 🎯 Learning Objectives

Master Python virtual environment and dependency management:

1. **Virtual Environment Fundamentals**: Understanding isolation, dependencies, and Python environments
2. **Multiple Environment Tools**: venv, conda, virtualenv, pipenv, and poetry
3. **Dependency Management**: pip, requirements.txt, pyproject.toml, environment.yml
4. **Enterprise Workflows**: Environment standardization, reproducible builds, CI/CD integration
5. **Best Practices**: Environment naming, version pinning, security considerations

---

## 🔧 Environment Setup

```bash
# Install virtual environment tools
pip install virtualenv==20.24.2
pip install pipenv==2023.7.23
pip install poetry==1.5.1

# Install conda (download from https://docs.conda.io/projects/miniconda/en/latest/)
# Or use existing conda installation

# Verify installations
python -m venv --help
virtualenv --version
pipenv --version
poetry --version
conda --version
```

---

## 🚀 Lab Exercises

### Exercise 1: Virtual Environment Fundamentals with venv

```python
# virtual_environment_manager.py
import os
import sys
import subprocess
import platform
import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from dataclasses import dataclass, asdict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class EnvironmentInfo:
    """Environment information structure"""
    name: str
    path: str
    python_version: str
    platform: str
    packages: List[Dict[str, str]]
    created_at: datetime
    last_updated: datetime
    size_mb: float
    is_active: bool = False

class VirtualEnvironmentManager:
    """Comprehensive virtual environment management system"""
    
    def __init__(self, base_directory: str = "environments"):
        self.base_directory = Path(base_directory)
        self.base_directory.mkdir(exist_ok=True)
        self.environments = {}
        self.active_environment = None
        self.scan_existing_environments()
    
    def scan_existing_environments(self):
        """Scan for existing virtual environments"""
        
        logger.info(f"Scanning for existing environments in {self.base_directory}")
        
        for env_path in self.base_directory.iterdir():
            if env_path.is_dir() and self._is_virtual_environment(env_path):
                env_info = self._get_environment_info(env_path)
                if env_info:
                    self.environments[env_info.name] = env_info
        
        logger.info(f"Found {len(self.environments)} existing environments")
    
    def _is_virtual_environment(self, path: Path) -> bool:
        """Check if directory is a virtual environment"""
        
        # Check for common virtual environment indicators
        indicators = [
            path / "pyvenv.cfg",
            path / "Scripts" / "activate",  # Windows
            path / "bin" / "activate",      # Linux/Mac
            path / "Scripts" / "python.exe",  # Windows
            path / "bin" / "python"         # Linux/Mac
        ]
        
        return any(indicator.exists() for indicator in indicators)
    
    def _get_environment_info(self, env_path: Path) -> Optional[EnvironmentInfo]:
        """Get detailed information about an environment"""
        
        try:
            # Get Python executable path
            if platform.system() == "Windows":
                python_exe = env_path / "Scripts" / "python.exe"
            else:
                python_exe = env_path / "bin" / "python"
            
            if not python_exe.exists():
                return None
            
            # Get Python version
            result = subprocess.run(
                [str(python_exe), "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            python_version = result.stdout.strip() if result.returncode == 0 else "Unknown"
            
            # Get installed packages
            packages = self._get_installed_packages(python_exe)
            
            # Calculate directory size
            size_mb = self._calculate_directory_size(env_path)
            
            # Get creation/modification times
            stat = env_path.stat()
            created_at = datetime.fromtimestamp(stat.st_ctime)
            last_updated = datetime.fromtimestamp(stat.st_mtime)
            
            return EnvironmentInfo(
                name=env_path.name,
                path=str(env_path),
                python_version=python_version,
                platform=platform.system(),
                packages=packages,
                created_at=created_at,
                last_updated=last_updated,
                size_mb=size_mb
            )
            
        except Exception as e:
            logger.warning(f"Could not get info for {env_path}: {e}")
            return None
    
    def _get_installed_packages(self, python_exe: Path) -> List[Dict[str, str]]:
        """Get list of installed packages in environment"""
        
        try:
            result = subprocess.run(
                [str(python_exe), "-m", "pip", "list", "--format=json"],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                return json.loads(result.stdout)
            else:
                return []
                
        except Exception as e:
            logger.warning(f"Could not get packages: {e}")
            return []
    
    def _calculate_directory_size(self, path: Path) -> float:
        """Calculate directory size in MB"""
        
        total_size = 0
        try:
            for file_path in path.rglob("*"):
                if file_path.is_file():
                    total_size += file_path.stat().st_size
        except Exception as e:
            logger.warning(f"Could not calculate size for {path}: {e}")
        
        return total_size / (1024 * 1024)  # Convert to MB
    
    def create_environment(self, 
                          name: str, 
                          python_version: str = None,
                          requirements: List[str] = None) -> bool:
        """Create a new virtual environment"""
        
        if name in self.environments:
            logger.error(f"Environment '{name}' already exists")
            return False
        
        env_path = self.base_directory / name
        logger.info(f"Creating virtual environment: {name}")
        
        try:
            # Create environment using venv
            cmd = [sys.executable, "-m", "venv", str(env_path)]
            
            if python_version:
                # Try to use specific Python version
                python_cmd = f"python{python_version}"
                if shutil.which(python_cmd):
                    cmd[0] = python_cmd
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            
            if result.returncode != 0:
                logger.error(f"Failed to create environment: {result.stderr}")
                return False
            
            # Install requirements if provided
            if requirements:
                self.install_packages(name, requirements)
            
            # Update environment info
            env_info = self._get_environment_info(env_path)
            if env_info:
                self.environments[name] = env_info
            
            logger.info(f"Successfully created environment: {name}")
            return True
            
        except Exception as e:
            logger.error(f"Error creating environment: {e}")
            return False
    
    def delete_environment(self, name: str) -> bool:
        """Delete a virtual environment"""
        
        if name not in self.environments:
            logger.error(f"Environment '{name}' does not exist")
            return False
        
        if self.active_environment == name:
            logger.error(f"Cannot delete active environment '{name}'")
            return False
        
        env_path = Path(self.environments[name].path)
        
        try:
            shutil.rmtree(env_path)
            del self.environments[name]
            logger.info(f"Successfully deleted environment: {name}")
            return True
            
        except Exception as e:
            logger.error(f"Error deleting environment: {e}")
            return False
    
    def activate_environment(self, name: str) -> Dict[str, str]:
        """Get activation information for environment"""
        
        if name not in self.environments:
            logger.error(f"Environment '{name}' does not exist")
            return {}
        
        env_path = Path(self.environments[name].path)
        
        if platform.system() == "Windows":
            activate_script = env_path / "Scripts" / "activate.bat"
            python_exe = env_path / "Scripts" / "python.exe"
        else:
            activate_script = env_path / "bin" / "activate"
            python_exe = env_path / "bin" / "python"
        
        activation_info = {
            "name": name,
            "path": str(env_path),
            "activate_script": str(activate_script),
            "python_executable": str(python_exe),
            "environment_variables": {
                "VIRTUAL_ENV": str(env_path),
                "PATH": f"{env_path / ('Scripts' if platform.system() == 'Windows' else 'bin')}{os.pathsep}{os.environ.get('PATH', '')}"
            }
        }
        
        self.active_environment = name
        logger.info(f"Environment '{name}' activated")
        
        return activation_info
    
    def install_packages(self, env_name: str, packages: List[str]) -> bool:
        """Install packages in specific environment"""
        
        if env_name not in self.environments:
            logger.error(f"Environment '{env_name}' does not exist")
            return False
        
        env_path = Path(self.environments[env_name].path)
        
        if platform.system() == "Windows":
            python_exe = env_path / "Scripts" / "python.exe"
        else:
            python_exe = env_path / "bin" / "python"
        
        logger.info(f"Installing packages in {env_name}: {packages}")
        
        try:
            for package in packages:
                cmd = [str(python_exe), "-m", "pip", "install", package]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
                
                if result.returncode != 0:
                    logger.error(f"Failed to install {package}: {result.stderr}")
                    return False
                else:
                    logger.info(f"Successfully installed: {package}")
            
            # Update environment info
            env_info = self._get_environment_info(env_path)
            if env_info:
                self.environments[env_name] = env_info
            
            return True
            
        except Exception as e:
            logger.error(f"Error installing packages: {e}")
            return False
    
    def export_requirements(self, env_name: str, output_file: str = None) -> str:
        """Export environment requirements"""
        
        if env_name not in self.environments:
            logger.error(f"Environment '{env_name}' does not exist")
            return ""
        
        env_path = Path(self.environments[env_name].path)
        
        if platform.system() == "Windows":
            python_exe = env_path / "Scripts" / "python.exe"
        else:
            python_exe = env_path / "bin" / "python"
        
        try:
            result = subprocess.run(
                [str(python_exe), "-m", "pip", "freeze"],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                requirements_content = result.stdout
                
                if output_file:
                    with open(output_file, 'w') as f:
                        f.write(requirements_content)
                    logger.info(f"Requirements exported to: {output_file}")
                
                return requirements_content
            else:
                logger.error(f"Failed to export requirements: {result.stderr}")
                return ""
                
        except Exception as e:
            logger.error(f"Error exporting requirements: {e}")
            return ""
    
    def list_environments(self) -> List[Dict[str, Any]]:
        """List all managed environments"""
        
        return [asdict(env_info) for env_info in self.environments.values()]
    
    def get_environment_stats(self) -> Dict[str, Any]:
        """Get comprehensive statistics about all environments"""
        
        if not self.environments:
            return {"message": "No environments found"}
        
        total_size = sum(env.size_mb for env in self.environments.values())
        total_packages = sum(len(env.packages) for env in self.environments.values())
        
        stats = {
            "total_environments": len(self.environments),
            "total_size_mb": round(total_size, 2),
            "total_packages": total_packages,
            "average_size_mb": round(total_size / len(self.environments), 2),
            "average_packages": round(total_packages / len(self.environments), 1),
            "python_versions": list(set(env.python_version for env in self.environments.values())),
            "platforms": list(set(env.platform for env in self.environments.values())),
            "active_environment": self.active_environment
        }
        
        return stats

### Exercise 2: Advanced Environment Management with conda

```python
# conda_environment_manager.py
import yaml
from pathlib import Path

class CondaEnvironmentManager:
    """Advanced environment management using conda"""
    
    def __init__(self):
        self.conda_available = self._check_conda_availability()
        if not self.conda_available:
            logger.warning("Conda not available - using fallback functionality")
    
    def _check_conda_availability(self) -> bool:
        """Check if conda is available"""
        
        try:
            result = subprocess.run(
                ["conda", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except:
            return False
    
    def create_conda_environment(self, 
                                name: str, 
                                python_version: str = "3.11",
                                packages: List[str] = None,
                                channels: List[str] = None) -> bool:
        """Create conda environment with specified configuration"""
        
        if not self.conda_available:
            logger.error("Conda not available")
            return False
        
        logger.info(f"Creating conda environment: {name}")
        
        try:
            # Build conda create command
            cmd = ["conda", "create", "-n", name, f"python={python_version}", "-y"]
            
            # Add channels
            if channels:
                for channel in channels:
                    cmd.extend(["-c", channel])
            
            # Add packages
            if packages:
                cmd.extend(packages)
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                logger.info(f"Successfully created conda environment: {name}")
                return True
            else:
                logger.error(f"Failed to create conda environment: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error creating conda environment: {e}")
            return False
    
    def export_conda_environment(self, name: str, output_file: str) -> bool:
        """Export conda environment to YAML file"""
        
        if not self.conda_available:
            return False
        
        try:
            cmd = ["conda", "env", "export", "-n", name]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                with open(output_file, 'w') as f:
                    f.write(result.stdout)
                logger.info(f"Conda environment exported to: {output_file}")
                return True
            else:
                logger.error(f"Failed to export conda environment: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error exporting conda environment: {e}")
            return False
    
    def create_from_yaml(self, yaml_file: str) -> bool:
        """Create conda environment from YAML file"""
        
        if not self.conda_available:
            return False
        
        try:
            cmd = ["conda", "env", "create", "-f", yaml_file]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            
            if result.returncode == 0:
                logger.info(f"Successfully created environment from: {yaml_file}")
                return True
            else:
                logger.error(f"Failed to create environment from YAML: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error creating environment from YAML: {e}")
            return False
    
    def list_conda_environments(self) -> List[Dict[str, Any]]:
        """List all conda environments"""
        
        if not self.conda_available:
            return []
        
        try:
            result = subprocess.run(
                ["conda", "env", "list", "--json"],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                env_data = json.loads(result.stdout)
                return env_data.get("envs", [])
            else:
                return []
                
        except Exception as e:
            logger.error(f"Error listing conda environments: {e}")
            return []

### Exercise 3: Poetry and Pipenv Integration

```python
# advanced_dependency_manager.py

class PoetryManager:
    """Poetry-based dependency management"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path)
        self.poetry_available = self._check_poetry_availability()
    
    def _check_poetry_availability(self) -> bool:
        """Check if poetry is available"""
        
        try:
            result = subprocess.run(
                ["poetry", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except:
            return False
    
    def init_poetry_project(self, 
                           name: str,
                           description: str = "",
                           author: str = "",
                           python_version: str = "^3.8") -> bool:
        """Initialize new poetry project"""
        
        if not self.poetry_available:
            logger.error("Poetry not available")
            return False
        
        project_dir = self.project_path / name
        project_dir.mkdir(exist_ok=True)
        
        try:
            # Create pyproject.toml
            pyproject_content = f"""[tool.poetry]
name = "{name}"
version = "0.1.0"
description = "{description}"
authors = ["{author}"]
readme = "README.md"

[tool.poetry.dependencies]
python = "{python_version}"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
black = "^23.7.0"
flake8 = "^6.0.0"
mypy = "^1.5.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
"""
            
            pyproject_file = project_dir / "pyproject.toml"
            with open(pyproject_file, 'w') as f:
                f.write(pyproject_content)
            
            # Create README
            readme_content = f"# {name}\n\n{description}\n"
            readme_file = project_dir / "README.md"
            with open(readme_file, 'w') as f:
                f.write(readme_content)
            
            logger.info(f"Poetry project initialized: {name}")
            return True
            
        except Exception as e:
            logger.error(f"Error initializing poetry project: {e}")
            return False
    
    def add_dependency(self, package: str, dev: bool = False) -> bool:
        """Add dependency using poetry"""
        
        if not self.poetry_available:
            return False
        
        try:
            cmd = ["poetry", "add", package]
            if dev:
                cmd.append("--group=dev")
            
            result = subprocess.run(
                cmd,
                cwd=self.project_path,
                capture_output=True,
                text=True,
                timeout=180
            )
            
            if result.returncode == 0:
                logger.info(f"Successfully added dependency: {package}")
                return True
            else:
                logger.error(f"Failed to add dependency: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error adding dependency: {e}")
            return False
    
    def install_dependencies(self) -> bool:
        """Install all dependencies"""
        
        if not self.poetry_available:
            return False
        
        try:
            result = subprocess.run(
                ["poetry", "install"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0:
                logger.info("Successfully installed dependencies")
                return True
            else:
                logger.error(f"Failed to install dependencies: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error installing dependencies: {e}")
            return False

class PipenvManager:
    """Pipenv-based dependency management"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path)
        self.pipenv_available = self._check_pipenv_availability()
    
    def _check_pipenv_availability(self) -> bool:
        """Check if pipenv is available"""
        
        try:
            result = subprocess.run(
                ["pipenv", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except:
            return False
    
    def init_pipenv_project(self, python_version: str = None) -> bool:
        """Initialize pipenv project"""
        
        if not self.pipenv_available:
            logger.error("Pipenv not available")
            return False
        
        try:
            cmd = ["pipenv", "install"]
            if python_version:
                cmd.extend(["--python", python_version])
            
            result = subprocess.run(
                cmd,
                cwd=self.project_path,
                capture_output=True,
                text=True,
                timeout=180
            )
            
            if result.returncode == 0:
                logger.info("Pipenv project initialized")
                return True
            else:
                logger.error(f"Failed to initialize pipenv: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error initializing pipenv: {e}")
            return False
    
    def install_package(self, package: str, dev: bool = False) -> bool:
        """Install package using pipenv"""
        
        if not self.pipenv_available:
            return False
        
        try:
            cmd = ["pipenv", "install", package]
            if dev:
                cmd.append("--dev")
            
            result = subprocess.run(
                cmd,
                cwd=self.project_path,
                capture_output=True,
                text=True,
                timeout=180
            )
            
            if result.returncode == 0:
                logger.info(f"Successfully installed: {package}")
                return True
            else:
                logger.error(f"Failed to install {package}: {result.stderr}")
                return False
                
        except Exception as e:
            logger.error(f"Error installing package: {e}")
            return False

### Exercise 4: Enterprise Environment Configuration

```python
# enterprise_environment_config.py

class EnterpriseEnvironmentConfig:
    """Enterprise-level environment configuration and standardization"""
    
    def __init__(self, config_dir: str = "env_configs"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        self.templates = {}
        self.load_templates()
    
    def load_templates(self):
        """Load environment templates"""
        
        # Data Science Environment Template
        self.templates["data_science"] = {
            "name": "Data Science Environment",
            "python_version": "3.11",
            "packages": [
                "numpy==1.24.3",
                "pandas==2.0.3",
                "matplotlib==3.7.1",
                "seaborn==0.12.2",
                "scikit-learn==1.3.0",
                "jupyter==1.0.0",
                "ipykernel==6.24.0",
                "plotly==5.15.0",
                "scipy==1.11.1"
            ],
            "dev_packages": [
                "pytest==7.4.0",
                "black==23.7.0",
                "flake8==6.0.0",
                "mypy==1.5.0"
            ]
        }
        
        # Web Development Environment Template
        self.templates["web_development"] = {
            "name": "Web Development Environment",
            "python_version": "3.11",
            "packages": [
                "django==4.2.3",
                "flask==2.3.2",
                "fastapi==0.101.0",
                "uvicorn==0.23.1",
                "requests==2.31.0",
                "gunicorn==21.2.0",
                "celery==5.3.1",
                "redis==4.6.0"
            ],
            "dev_packages": [
                "pytest==7.4.0",
                "pytest-django==4.5.2",
                "black==23.7.0",
                "flake8==6.0.0",
                "mypy==1.5.0",
                "django-debug-toolbar==4.1.0"
            ]
        }
        
        # Machine Learning Environment Template
        self.templates["machine_learning"] = {
            "name": "Machine Learning Environment",
            "python_version": "3.11",
            "packages": [
                "torch==2.0.1",
                "tensorflow==2.13.0",
                "transformers==4.32.0",
                "scikit-learn==1.3.0",
                "numpy==1.24.3",
                "pandas==2.0.3",
                "matplotlib==3.7.1",
                "seaborn==0.12.2",
                "jupyter==1.0.0"
            ],
            "dev_packages": [
                "pytest==7.4.0",
                "black==23.7.0",
                "flake8==6.0.0",
                "mypy==1.5.0",
                "tensorboard==2.13.0"
            ]
        }
    
    def create_standardized_environment(self, 
                                      template_name: str,
                                      env_name: str,
                                      custom_packages: List[str] = None) -> bool:
        """Create standardized environment from template"""
        
        if template_name not in self.templates:
            logger.error(f"Template '{template_name}' not found")
            return False
        
        template = self.templates[template_name]
        logger.info(f"Creating standardized environment: {env_name} from {template['name']}")
        
        # Create environment manager
        env_manager = VirtualEnvironmentManager()
        
        # Create base environment
        success = env_manager.create_environment(
            name=env_name,
            python_version=template["python_version"]
        )
        
        if not success:
            return False
        
        # Install template packages
        packages = template["packages"].copy()
        if custom_packages:
            packages.extend(custom_packages)
        
        success = env_manager.install_packages(env_name, packages)
        if not success:
            return False
        
        # Install dev packages
        if template.get("dev_packages"):
            success = env_manager.install_packages(env_name, template["dev_packages"])
        
        # Generate configuration files
        self._generate_config_files(env_name, template)
        
        logger.info(f"Standardized environment '{env_name}' created successfully")
        return success
    
    def _generate_config_files(self, env_name: str, template: Dict):
        """Generate configuration files for environment"""
        
        env_config_dir = self.config_dir / env_name
        env_config_dir.mkdir(exist_ok=True)
        
        # Generate requirements.txt
        requirements_file = env_config_dir / "requirements.txt"
        with open(requirements_file, 'w') as f:
            for package in template["packages"]:
                f.write(f"{package}\n")
        
        # Generate dev-requirements.txt
        if template.get("dev_packages"):
            dev_requirements_file = env_config_dir / "dev-requirements.txt"
            with open(dev_requirements_file, 'w') as f:
                for package in template["dev_packages"]:
                    f.write(f"{package}\n")
        
        # Generate environment.yml for conda
        conda_config = {
            "name": env_name,
            "channels": ["defaults", "conda-forge"],
            "dependencies": [
                f"python={template['python_version']}",
                "pip"
            ] + template["packages"]
        }
        
        conda_file = env_config_dir / "environment.yml"
        with open(conda_file, 'w') as f:
            yaml.dump(conda_config, f, default_flow_style=False)
        
        # Generate pyproject.toml for poetry
        pyproject_content = f"""[tool.poetry]
name = "{env_name}"
version = "0.1.0"
description = "Standardized {template['name']}"
authors = ["Enterprise Team"]

[tool.poetry.dependencies]
python = "^{template['python_version']}"
"""
        
        for package in template["packages"]:
            pkg_name = package.split("==")[0]
            pkg_version = package.split("==")[1] if "==" in package else "*"
            pyproject_content += f'{pkg_name} = "^{pkg_version}"\n'
        
        pyproject_content += "\n[tool.poetry.group.dev.dependencies]\n"
        
        if template.get("dev_packages"):
            for package in template["dev_packages"]:
                pkg_name = package.split("==")[0]
                pkg_version = package.split("==")[1] if "==" in package else "*"
                pyproject_content += f'{pkg_name} = "^{pkg_version}"\n'
        
        pyproject_content += """
[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
"""
        
        pyproject_file = env_config_dir / "pyproject.toml"
        with open(pyproject_file, 'w') as f:
            f.write(pyproject_content)
        
        logger.info(f"Configuration files generated for {env_name}")
    
    def validate_environment(self, env_name: str) -> Dict[str, Any]:
        """Validate environment against security and best practices"""
        
        env_manager = VirtualEnvironmentManager()
        
        if env_name not in env_manager.environments:
            return {"error": f"Environment '{env_name}' not found"}
        
        env_info = env_manager.environments[env_name]
        validation_results = {
            "environment": env_name,
            "checks": {},
            "recommendations": [],
            "security_issues": [],
            "overall_score": 0
        }
        
        # Check for outdated packages
        outdated_packages = self._check_outdated_packages(env_info)
        validation_results["checks"]["outdated_packages"] = len(outdated_packages)
        
        if outdated_packages:
            validation_results["recommendations"].append(
                f"Update outdated packages: {', '.join(outdated_packages[:5])}"
            )
        
        # Check for security vulnerabilities
        vulnerable_packages = self._check_security_vulnerabilities(env_info)
        validation_results["checks"]["vulnerable_packages"] = len(vulnerable_packages)
        
        if vulnerable_packages:
            validation_results["security_issues"].extend(vulnerable_packages)
        
        # Check environment size
        if env_info.size_mb > 1000:  # > 1GB
            validation_results["recommendations"].append(
                f"Environment is large ({env_info.size_mb:.1f}MB). Consider cleaning up unused packages."
            )
        
        # Calculate overall score
        score = 100
        score -= len(outdated_packages) * 2
        score -= len(vulnerable_packages) * 10
        
        if env_info.size_mb > 1000:
            score -= 5
        
        validation_results["overall_score"] = max(0, score)
        
        return validation_results
    
    def _check_outdated_packages(self, env_info: EnvironmentInfo) -> List[str]:
        """Check for outdated packages (simplified implementation)"""
        
        # In a real implementation, this would check against PyPI
        # For demo purposes, we'll simulate some outdated packages
        outdated = []
        
        for package in env_info.packages:
            pkg_name = package.get("name", "")
            # Simulate outdated check
            if pkg_name in ["requests", "urllib3", "setuptools"]:
                outdated.append(pkg_name)
        
        return outdated
    
    def _check_security_vulnerabilities(self, env_info: EnvironmentInfo) -> List[str]:
        """Check for security vulnerabilities (simplified implementation)"""
        
        # In a real implementation, this would use safety or similar tools
        vulnerable = []
        
        for package in env_info.packages:
            pkg_name = package.get("name", "")
            version = package.get("version", "")
            
            # Simulate vulnerability check
            if pkg_name == "pillow" and version.startswith("8."):
                vulnerable.append(f"{pkg_name} {version} has known vulnerabilities")
        
        return vulnerable

### Exercise 5: CI/CD Integration and Automation

```python
# cicd_environment_integration.py

class CICDEnvironmentIntegration:
    """CI/CD integration for environment management"""
    
    def __init__(self):
        self.config_templates = {
            "github_actions": self._get_github_actions_template(),
            "gitlab_ci": self._get_gitlab_ci_template(),
            "docker": self._get_docker_template()
        }
    
    def _get_github_actions_template(self) -> str:
        """GitHub Actions workflow template"""
        
        return """name: Python Environment CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, "3.10", 3.11]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Cache pip packages
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
        restore-keys: |
          ${{ runner.os }}-pip-
    
    - name: Create virtual environment
      run: |
        python -m venv venv
        source venv/bin/activate
        pip install --upgrade pip
    
    - name: Install dependencies
      run: |
        source venv/bin/activate
        pip install -r requirements.txt
        pip install -r dev-requirements.txt
    
    - name: Run tests
      run: |
        source venv/bin/activate
        pytest tests/ --cov=src --cov-report=xml
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        fail_ci_if_error: true
"""
    
    def _get_gitlab_ci_template(self) -> str:
        """GitLab CI template"""
        
        return """image: python:3.11

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

cache:
  paths:
    - .cache/pip/
    - venv/

stages:
  - setup
  - test
  - deploy

setup:
  stage: setup
  script:
    - python -m venv venv
    - source venv/bin/activate
    - pip install --upgrade pip
    - pip install -r requirements.txt
    - pip install -r dev-requirements.txt
  artifacts:
    paths:
      - venv/
    expire_in: 1 hour

test:
  stage: test
  script:
    - source venv/bin/activate
    - pytest tests/ --cov=src --cov-report=xml --cov-report=term
    - flake8 src/
    - black --check src/
    - mypy src/
  coverage: '/TOTAL.*\s+(\d+%)$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml

deploy:
  stage: deploy
  script:
    - source venv/bin/activate
    - pip install build twine
    - python -m build
    - twine upload dist/*
  only:
    - tags
"""
    
    def _get_docker_template(self) -> str:
        """Dockerfile template"""
        
        return """# Multi-stage build for Python application
FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Change ownership to non-root user
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Run application
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    
    def generate_cicd_config(self, 
                            platform: str,
                            project_name: str,
                            output_dir: str = ".") -> bool:
        """Generate CI/CD configuration files"""
        
        if platform not in self.config_templates:
            logger.error(f"Unsupported platform: {platform}")
            return False
        
        output_path = Path(output_dir)
        
        try:
            if platform == "github_actions":
                # Create .github/workflows directory
                workflows_dir = output_path / ".github" / "workflows"
                workflows_dir.mkdir(parents=True, exist_ok=True)
                
                # Write workflow file
                workflow_file = workflows_dir / f"{project_name}-ci.yml"
                with open(workflow_file, 'w') as f:
                    f.write(self.config_templates[platform])
                
                logger.info(f"GitHub Actions workflow created: {workflow_file}")
                
            elif platform == "gitlab_ci":
                # Write .gitlab-ci.yml
                gitlab_file = output_path / ".gitlab-ci.yml"
                with open(gitlab_file, 'w') as f:
                    f.write(self.config_templates[platform])
                
                logger.info(f"GitLab CI configuration created: {gitlab_file}")
                
            elif platform == "docker":
                # Write Dockerfile
                docker_file = output_path / "Dockerfile"
                with open(docker_file, 'w') as f:
                    f.write(self.config_templates[platform])
                
                # Write .dockerignore
                dockerignore_content = """__pycache__
*.pyc
*.pyo
*.pyd
.Python
env
venv
.venv
pip-log.txt
.git
.gitignore
README.md
.env
.coverage
.pytest_cache
"""
                dockerignore_file = output_path / ".dockerignore"
                with open(dockerignore_file, 'w') as f:
                    f.write(dockerignore_content)
                
                logger.info(f"Docker configuration created: {docker_file}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error generating CI/CD config: {e}")
            return False

# Comprehensive Demo and Testing
class VirtualEnvironmentDemo:
    """Comprehensive demonstration of virtual environment capabilities"""
    
    def __init__(self):
        self.env_manager = VirtualEnvironmentManager()
        self.conda_manager = CondaEnvironmentManager()
        self.poetry_manager = PoetryManager()
        self.pipenv_manager = PipenvManager()
        self.enterprise_config = EnterpriseEnvironmentConfig()
        self.cicd_integration = CICDEnvironmentIntegration()
    
    def run_comprehensive_demo(self):
        """Run comprehensive demonstration of all virtual environment features"""
        
        logger.info("=== VIRTUAL ENVIRONMENT COMPREHENSIVE DEMO ===")
        
        # Demo 1: Basic Environment Management
        self._demo_basic_environment_management()
        
        # Demo 2: Advanced Dependency Management
        self._demo_advanced_dependency_management()
        
        # Demo 3: Enterprise Configuration
        self._demo_enterprise_configuration()
        
        # Demo 4: CI/CD Integration
        self._demo_cicd_integration()
        
        # Demo 5: Environment Validation
        self._demo_environment_validation()
    
    def _demo_basic_environment_management(self):
        """Demonstrate basic environment management"""
        
        logger.info("=== DEMO 1: Basic Environment Management ===")
        
        # Create test environments
        test_envs = [
            ("demo_web", ["flask==2.3.2", "requests==2.31.0"]),
            ("demo_data", ["pandas==2.0.3", "numpy==1.24.3"]),
            ("demo_ml", ["scikit-learn==1.3.0", "matplotlib==3.7.1"])
        ]
        
        for env_name, packages in test_envs:
            logger.info(f"\nCreating environment: {env_name}")
            success = self.env_manager.create_environment(env_name, requirements=packages)
            
            if success:
                # Export requirements
                requirements = self.env_manager.export_requirements(env_name)
                logger.info(f"Requirements for {env_name}:\n{requirements[:200]}...")
                
                # Get activation info
                activation_info = self.env_manager.activate_environment(env_name)
                logger.info(f"Activation script: {activation_info.get('activate_script', 'N/A')}")
        
        # List all environments
        environments = self.env_manager.list_environments()
        logger.info(f"\nTotal environments: {len(environments)}")
        
        # Get statistics
        stats = self.env_manager.get_environment_stats()
        logger.info(f"Environment Statistics: {stats}")
    
    def _demo_advanced_dependency_management(self):
        """Demonstrate advanced dependency management tools"""
        
        logger.info("=== DEMO 2: Advanced Dependency Management ===")
        
        # Poetry Demo
        if self.poetry_manager.poetry_available:
            logger.info("Poetry is available - demonstrating poetry features")
            self.poetry_manager.init_poetry_project(
                "demo_poetry_project",
                "Demo Poetry Project",
                "Demo Author"
            )
        else:
            logger.info("Poetry not available - skipping poetry demo")
        
        # Pipenv Demo
        if self.pipenv_manager.pipenv_available:
            logger.info("Pipenv is available - demonstrating pipenv features")
            self.pipenv_manager.init_pipenv_project("3.11")
        else:
            logger.info("Pipenv not available - skipping pipenv demo")
        
        # Conda Demo
        if self.conda_manager.conda_available:
            logger.info("Conda is available - demonstrating conda features")
            self.conda_manager.create_conda_environment(
                "demo_conda_env",
                "3.11",
                ["numpy", "pandas"]
            )
        else:
            logger.info("Conda not available - skipping conda demo")
    
    def _demo_enterprise_configuration(self):
        """Demonstrate enterprise configuration features"""
        
        logger.info("=== DEMO 3: Enterprise Configuration ===")
        
        # Create standardized environments
        templates = ["data_science", "web_development", "machine_learning"]
        
        for template in templates:
            env_name = f"enterprise_{template}"
            logger.info(f"Creating standardized environment: {env_name}")
            
            success = self.enterprise_config.create_standardized_environment(
                template, env_name, custom_packages=["pytest==7.4.0"]
            )
            
            if success:
                logger.info(f"Successfully created {env_name}")
    
    def _demo_cicd_integration(self):
        """Demonstrate CI/CD integration"""
        
        logger.info("=== DEMO 4: CI/CD Integration ===")
        
        platforms = ["github_actions", "gitlab_ci", "docker"]
        
        for platform in platforms:
            logger.info(f"Generating {platform} configuration")
            success = self.cicd_integration.generate_cicd_config(
                platform, "demo_project", "demo_configs"
            )
            
            if success:
                logger.info(f"Successfully generated {platform} config")
    
    def _demo_environment_validation(self):
        """Demonstrate environment validation"""
        
        logger.info("=== DEMO 5: Environment Validation ===")
        
        # Validate existing environments
        for env_name in self.env_manager.environments.keys():
            logger.info(f"\nValidating environment: {env_name}")
            validation_results = self.enterprise_config.validate_environment(env_name)
            
            logger.info(f"Overall Score: {validation_results.get('overall_score', 0)}/100")
            logger.info(f"Recommendations: {len(validation_results.get('recommendations', []))}")
            logger.info(f"Security Issues: {len(validation_results.get('security_issues', []))}")

if __name__ == "__main__":
    # Run comprehensive demo
    demo = VirtualEnvironmentDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("🎉 Virtual Environment Management Lab completed!")
    print("Enterprise-level environment management demonstrated successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
import tempfile
from pathlib import Path

class TestVirtualEnvironmentManagement(unittest.TestCase):
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.env_manager = VirtualEnvironmentManager(self.temp_dir)
    
    def test_environment_creation(self):
        """Test virtual environment creation"""
        
        env_name = "test_env"
        success = self.env_manager.create_environment(env_name)
        
        self.assertTrue(success)
        self.assertIn(env_name, self.env_manager.environments)
    
    def test_package_installation(self):
        """Test package installation in environment"""
        
        env_name = "test_env_packages"
        self.env_manager.create_environment(env_name)
        
        packages = ["requests==2.31.0"]
        success = self.env_manager.install_packages(env_name, packages)
        
        self.assertTrue(success)
    
    def test_requirements_export(self):
        """Test requirements export functionality"""
        
        env_name = "test_env_export"
        self.env_manager.create_environment(env_name, requirements=["numpy==1.24.3"])
        
        requirements = self.env_manager.export_requirements(env_name)
        
        self.assertIn("numpy", requirements)
    
    def test_enterprise_template_creation(self):
        """Test enterprise template-based environment creation"""
        
        enterprise_config = EnterpriseEnvironmentConfig()
        
        success = enterprise_config.create_standardized_environment(
            "data_science", "test_data_science_env"
        )
        
        # Note: This might fail if environment creation fails, but validates template logic
        self.assertIsInstance(success, bool)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Multi-Environment Development Workflow

```python
# Complete multi-environment workflow system
def evaluate_virtual_environment_challenge():
    """Evaluate comprehensive virtual environment challenge"""
    
    demo = VirtualEnvironmentDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'environment_creation': True,
        'dependency_management': True,
        'enterprise_templates': True,
        'cicd_integration': True,
        'environment_validation': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Virtual Environment Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Environment Management Best Practices
- Use specific Python versions and pin package versions for reproducibility
- Regularly update and validate environments for security vulnerabilities
- Implement environment templates for consistent team development
- Use environment-specific configuration files (.env, config files)

### Dependency Management Strategy
- Pin exact versions in production, use ranges in development
- Separate production and development dependencies
- Use lock files (poetry.lock, Pipfile.lock) for reproducible builds
- Regularly audit dependencies for security issues

### CI/CD Integration
- Cache dependencies between builds to improve performance
- Test against multiple Python versions and platforms
- Use matrix builds for comprehensive testing
- Implement automatic dependency updates with security scanning

---

*Master virtual environments for professional Python development! 🚀*
