#!/usr/bin/env python3
"""
AI Services Lab - Virtual Machine Loader
========================================
This Python script provides backend functionality for the lab environment
without requiring Guacamole or other heavy virtualization solutions.
"""

import sys
import json
import subprocess
import os
from datetime import datetime

class LabVMLoader:
    """Simple VM-like environment for AI Services labs."""
    
    def __init__(self):
        self.session_id = f"lab_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.working_directory = os.getcwd()
        self.environment_ready = False
        
    def check_environment(self):
        """Check if the Python environment is properly set up."""
        try:
            # Check Python version
            python_version = sys.version
            
            # Check essential packages
            required_packages = ['numpy', 'pandas', 'matplotlib', 'requests']
            available_packages = []
            missing_packages = []
            
            for package in required_packages:
                try:
                    __import__(package)
                    available_packages.append(package)
                except ImportError:
                    missing_packages.append(package)
            
            # Environment status
            status = {
                'python_version': python_version,
                'working_directory': self.working_directory,
                'available_packages': available_packages,
                'missing_packages': missing_packages,
                'environment_ready': len(missing_packages) == 0
            }
            
            self.environment_ready = status['environment_ready']
            return status
            
        except Exception as e:
            return {'error': str(e), 'environment_ready': False}
    
    def execute_python_code(self, code):
        """Execute Python code and return results."""
        try:
            # Create a temporary file for code execution
            temp_file = f"temp_lab_code_{self.session_id}.py"
            
            with open(temp_file, 'w') as f:
                f.write(code)
            
            # Execute the code
            result = subprocess.run(
                [sys.executable, temp_file],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Clean up
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            return {
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode,
                'execution_time': datetime.now().isoformat()
            }
            
        except subprocess.TimeoutExpired:
            return {'error': 'Code execution timed out (30s limit)'}
        except Exception as e:
            return {'error': str(e)}
    
    def install_package(self, package_name):
        """Install a Python package using pip."""
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'install', package_name],
                capture_output=True,
                text=True
            )
            
            return {
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr
            }
        except Exception as e:
            return {'error': str(e), 'success': False}
    
    def get_lab_environment_info(self):
        """Get comprehensive lab environment information."""
        env_check = self.check_environment()
        
        info = {
            'session_id': self.session_id,
            'timestamp': datetime.now().isoformat(),
            'environment': env_check,
            'system_info': {
                'platform': sys.platform,
                'python_executable': sys.executable,
                'python_path': sys.path[:3]  # First 3 entries
            }
        }
        
        return info

def main():
    """Main function for command-line usage."""
    vm = LabVMLoader()
    
    print("AI Services Lab - VM Loader")
    print("=" * 40)
    
    # Check environment
    env_status = vm.check_environment()
    print(f"Python Version: {env_status.get('python_version', 'Unknown')}")
    print(f"Working Directory: {env_status.get('working_directory', 'Unknown')}")
    print(f"Available Packages: {', '.join(env_status.get('available_packages', []))}")
    
    if env_status.get('missing_packages'):
        print(f"Missing Packages: {', '.join(env_status['missing_packages'])}")
        print("\nTo install missing packages, run:")
        for package in env_status['missing_packages']:
            print(f"  pip install {package}")
    
    print(f"\nEnvironment Ready: {'✅ Yes' if env_status.get('environment_ready') else '❌ No'}")
    
    # Interactive mode
    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        print("\nEntering interactive mode. Type 'exit' to quit.")
        while True:
            try:
                code = input("\n>>> ")
                if code.lower() in ['exit', 'quit']:
                    break
                    
                if code.strip():
                    result = vm.execute_python_code(code)
                    if 'error' in result:
                        print(f"Error: {result['error']}")
                    else:
                        if result['stdout']:
                            print(result['stdout'], end='')
                        if result['stderr']:
                            print(f"Error: {result['stderr']}", end='')
                            
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except EOFError:
                break

if __name__ == "__main__":
    main()
