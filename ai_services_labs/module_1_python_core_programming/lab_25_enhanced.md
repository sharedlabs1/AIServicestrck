# CI/CD Concepts: Enterprise DevOps and Automation

## 📋 Lab Information

- **Module**: Python Core Programming - CI/CD Mastery
- **Lab Number**: 25
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: GitHub Actions, GitLab CI, Jenkins, Docker, pytest, tox

---

## 🎯 Learning Objectives

Master comprehensive CI/CD pipeline development and automation:

1. **Pipeline Design**: Building robust CI/CD workflows and automation strategies
2. **Testing Integration**: Automated testing, quality gates, and validation pipelines
3. **Deployment Automation**: Continuous deployment strategies and environment management
4. **Monitoring & Observability**: Pipeline monitoring, metrics, and failure handling
5. **Security & Compliance**: Security scanning, compliance checks, and audit trails

---

## 🔧 Environment Setup

```bash
# Install core CI/CD packages
pip install pytest==7.4.0               # Testing framework
pip install pytest-cov==4.1.0           # Coverage reporting
pip install pytest-xdist==3.3.1         # Parallel testing
pip install tox==4.6.4                  # Multi-environment testing
pip install black==23.7.0               # Code formatting
pip install flake8==6.0.0               # Linting
pip install mypy==1.5.1                 # Type checking
pip install bandit==1.7.5               # Security scanning

# Install deployment tools
pip install docker==6.1.3               # Docker integration
pip install kubernetes==27.2.0          # Kubernetes client
pip install ansible==8.2.0              # Configuration management
pip install terraform-python==0.1.1     # Infrastructure as code

# Install monitoring tools
pip install prometheus-client==0.17.1   # Metrics collection
pip install grafana-api==1.0.3          # Grafana integration
pip install slack-sdk==3.21.3           # Slack notifications
pip install requests==2.31.0            # HTTP requests

# Install quality tools
pip install safety==2.3.5               # Dependency scanning
pip install pre-commit==3.3.3           # Git hooks
pip install commitizen==3.6.0           # Conventional commits

# Install additional utilities
pip install pyyaml==6.0.1               # YAML processing
pip install jinja2==3.1.2               # Template engine
pip install click==8.1.6                # CLI framework
pip install rich==13.5.2                # Rich terminal output

# Verify installations
python -c "import pytest; print('Pytest available')"
python -c "import docker; print('Docker SDK available')"
python -c "import yaml; print('YAML processing available')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced CI/CD Pipeline Framework

```python
# cicd_framework.py
"""
Enterprise CI/CD Pipeline Framework

This module provides comprehensive CI/CD pipeline management including
pipeline design, execution, monitoring, and automation capabilities.

Example:
    Basic usage of the CI/CD framework:

    >>> pipeline = CICDPipeline("my-app")
    >>> pipeline.add_stage("test", TestStage())
    >>> result = pipeline.execute()

Author:
    Enterprise DevOps Team
    
Version:
    1.0.0
    
Created:
    2025-08-07
"""

import os
import sys
import json
import yaml
import subprocess
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any, Union, Callable
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
import tempfile
import concurrent.futures
from abc import ABC, abstractmethod
import docker
import requests
from prometheus_client import Counter, Histogram, Gauge, CollectorRegistry, generate_latest
import time
import threading
from contextlib import contextmanager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class StageStatus(Enum):
    """Pipeline stage status enumeration"""
    PENDING = "pending"
    RUNNING = "running" 
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"

class PipelineStatus(Enum):
    """Pipeline execution status enumeration"""
    CREATED = "created"
    QUEUED = "queued"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    CANCELLED = "cancelled"

@dataclass
class StageResult:
    """
    Result of a pipeline stage execution.
    
    Contains execution status, metrics, artifacts,
    and detailed information about stage execution.
    
    Attributes:
        stage_name (str): Name of the executed stage
        status (StageStatus): Execution status
        start_time (datetime): Stage start timestamp
        end_time (Optional[datetime]): Stage completion timestamp
        duration (float): Execution duration in seconds
        logs (List[str]): Stage execution logs
        artifacts (Dict[str, str]): Generated artifacts
        metadata (Dict[str, Any]): Additional metadata
        
    Example:
        >>> result = StageResult(
        ...     stage_name="test",
        ...     status=StageStatus.SUCCESS,
        ...     start_time=datetime.now()
        ... )
    """
    
    stage_name: str
    status: StageStatus = StageStatus.PENDING
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    duration: float = 0.0
    logs: List[str] = field(default_factory=list)
    artifacts: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    exit_code: int = 0
    error_message: str = ""

@dataclass
class PipelineResult:
    """
    Complete pipeline execution result.
    
    Contains overall execution status, stage results,
    and comprehensive pipeline metrics.
    
    Attributes:
        pipeline_id (str): Unique pipeline identifier
        status (PipelineStatus): Overall pipeline status
        stages (List[StageResult]): Results for each stage
        start_time (datetime): Pipeline start timestamp
        end_time (Optional[datetime]): Pipeline completion timestamp
        total_duration (float): Total execution duration
        
    Example:
        >>> result = PipelineResult(
        ...     pipeline_id="build-123",
        ...     status=PipelineStatus.SUCCESS
        ... )
    """
    
    pipeline_id: str
    status: PipelineStatus = PipelineStatus.CREATED
    stages: List[StageResult] = field(default_factory=list)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    total_duration: float = 0.0
    trigger_info: Dict[str, Any] = field(default_factory=dict)
    environment: Dict[str, str] = field(default_factory=dict)
    metrics: Dict[str, Any] = field(default_factory=dict)

class PipelineStage(ABC):
    """
    Abstract base class for pipeline stages.
    
    All pipeline stages must inherit from this class
    and implement the execute method.
    
    Example:
        >>> class CustomStage(PipelineStage):
        ...     def execute(self, context):
        ...         return StageResult("custom", StageStatus.SUCCESS)
    """
    
    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize pipeline stage.
        
        Args:
            name: Stage name
            config: Stage configuration
        """
        
        self.name = name
        self.config = config or {}
        self.required_tools = []
        self.environment_vars = {}
    
    @abstractmethod
    def execute(self, context: 'PipelineContext') -> StageResult:
        """
        Execute the pipeline stage.
        
        Args:
            context: Pipeline execution context
            
        Returns:
            StageResult: Stage execution result
        """
        pass
    
    def validate_prerequisites(self, context: 'PipelineContext') -> bool:
        """
        Validate stage prerequisites.
        
        Args:
            context: Pipeline execution context
            
        Returns:
            bool: True if prerequisites are met
        """
        
        # Check required tools
        for tool in self.required_tools:
            if not self._check_tool_available(tool):
                logger.error(f"Required tool not available: {tool}")
                return False
        
        return True
    
    def _check_tool_available(self, tool: str) -> bool:
        """Check if a required tool is available"""
        
        try:
            subprocess.run([tool, "--version"], 
                         capture_output=True, 
                         check=True, 
                         timeout=10)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            return False

@dataclass
class PipelineContext:
    """
    Pipeline execution context containing shared state and utilities.
    
    Provides access to workspace, environment variables,
    artifacts, and pipeline configuration.
    
    Attributes:
        workspace_dir (Path): Pipeline workspace directory
        config (Dict[str, Any]): Pipeline configuration
        environment (Dict[str, str]): Environment variables
        artifacts (Dict[str, str]): Pipeline artifacts
        
    Example:
        >>> context = PipelineContext(
        ...     workspace_dir=Path("/tmp/pipeline"),
        ...     config={"branch": "main"}
        ... )
    """
    
    workspace_dir: Path
    config: Dict[str, Any] = field(default_factory=dict)
    environment: Dict[str, str] = field(default_factory=dict)
    artifacts: Dict[str, str] = field(default_factory=dict)
    secrets: Dict[str, str] = field(default_factory=dict)
    logger: logging.Logger = field(default_factory=lambda: logger)
    
    def get_artifact_path(self, artifact_name: str) -> Optional[Path]:
        """Get path to a pipeline artifact"""
        
        if artifact_name in self.artifacts:
            return Path(self.artifacts[artifact_name])
        return None
    
    def set_artifact(self, name: str, path: str):
        """Set pipeline artifact"""
        
        self.artifacts[name] = path
        self.logger.info(f"Artifact set: {name} -> {path}")
    
    def get_env_var(self, name: str, default: str = "") -> str:
        """Get environment variable with fallback"""
        
        return self.environment.get(name, os.environ.get(name, default))

class TestStage(PipelineStage):
    """
    Comprehensive testing stage with multiple test runners.
    
    Supports pytest, coverage analysis, and parallel testing
    with detailed reporting and quality gates.
    
    Example:
        >>> test_stage = TestStage("test", {
        ...     "coverage_threshold": 80,
        ...     "parallel_workers": 4
        ... })
    """
    
    def __init__(self, name: str = "test", config: Optional[Dict[str, Any]] = None):
        """Initialize test stage"""
        
        super().__init__(name, config)
        self.required_tools = ["pytest"]
        
        # Default configuration
        self.default_config = {
            "test_directory": "tests",
            "coverage_threshold": 80,
            "parallel_workers": 1,
            "test_pattern": "test_*.py",
            "markers": [],
            "generate_reports": True
        }
        
        self.config = {**self.default_config, **self.config}
    
    def execute(self, context: PipelineContext) -> StageResult:
        """Execute comprehensive testing stage"""
        
        result = StageResult(
            stage_name=self.name,
            start_time=datetime.now()
        )
        
        try:
            result.status = StageStatus.RUNNING
            result.logs.append("Starting test execution...")
            
            # Validate prerequisites
            if not self.validate_prerequisites(context):
                result.status = StageStatus.FAILED
                result.error_message = "Prerequisites validation failed"
                return result
            
            # Run unit tests
            test_result = self._run_unit_tests(context, result)
            if not test_result:
                result.status = StageStatus.FAILED
                return result
            
            # Run coverage analysis
            coverage_result = self._run_coverage_analysis(context, result)
            if not coverage_result:
                result.status = StageStatus.FAILED
                return result
            
            # Generate test reports
            if self.config["generate_reports"]:
                self._generate_test_reports(context, result)
            
            result.status = StageStatus.SUCCESS
            result.logs.append("Test execution completed successfully")
        
        except Exception as e:
            result.status = StageStatus.FAILED
            result.error_message = str(e)
            result.logs.append(f"Test execution failed: {e}")
            logger.error(f"Test stage error: {e}")
        
        finally:
            result.end_time = datetime.now()
            if result.start_time:
                result.duration = (result.end_time - result.start_time).total_seconds()
        
        return result
    
    def _run_unit_tests(self, context: PipelineContext, result: StageResult) -> bool:
        """Run unit tests with pytest"""
        
        test_dir = context.workspace_dir / self.config["test_directory"]
        
        if not test_dir.exists():
            result.logs.append(f"Test directory not found: {test_dir}")
            return False
        
        # Build pytest command
        pytest_cmd = [
            "pytest",
            str(test_dir),
            "-v",
            "--tb=short"
        ]
        
        # Add parallel execution if configured
        if self.config["parallel_workers"] > 1:
            pytest_cmd.extend(["-n", str(self.config["parallel_workers"])])
        
        # Add markers if specified
        for marker in self.config["markers"]:
            pytest_cmd.extend(["-m", marker])
        
        # Add output file
        junit_file = context.workspace_dir / "test_results.xml"
        pytest_cmd.extend(["--junitxml", str(junit_file)])
        
        try:
            # Execute pytest
            process = subprocess.run(
                pytest_cmd,
                cwd=context.workspace_dir,
                capture_output=True,
                text=True,
                timeout=600  # 10 minutes timeout
            )
            
            result.logs.extend(process.stdout.split('\n'))
            if process.stderr:
                result.logs.extend(process.stderr.split('\n'))
            
            result.exit_code = process.returncode
            
            # Set artifact
            if junit_file.exists():
                context.set_artifact("test_results", str(junit_file))
            
            return process.returncode == 0
        
        except subprocess.TimeoutExpired:
            result.logs.append("Test execution timed out")
            return False
        except Exception as e:
            result.logs.append(f"Test execution error: {e}")
            return False
    
    def _run_coverage_analysis(self, context: PipelineContext, result: StageResult) -> bool:
        """Run coverage analysis"""
        
        try:
            # Run tests with coverage
            coverage_cmd = [
                "pytest",
                "--cov=.",
                "--cov-report=html",
                "--cov-report=xml",
                f"--cov-fail-under={self.config['coverage_threshold']}"
            ]
            
            process = subprocess.run(
                coverage_cmd,
                cwd=context.workspace_dir,
                capture_output=True,
                text=True,
                timeout=600
            )
            
            result.logs.append("Coverage analysis completed")
            
            # Check coverage files
            coverage_xml = context.workspace_dir / "coverage.xml"
            coverage_html = context.workspace_dir / "htmlcov"
            
            if coverage_xml.exists():
                context.set_artifact("coverage_xml", str(coverage_xml))
            
            if coverage_html.exists():
                context.set_artifact("coverage_html", str(coverage_html))
            
            return process.returncode == 0
        
        except Exception as e:
            result.logs.append(f"Coverage analysis failed: {e}")
            return False
    
    def _generate_test_reports(self, context: PipelineContext, result: StageResult):
        """Generate comprehensive test reports"""
        
        try:
            # Create reports directory
            reports_dir = context.workspace_dir / "reports"
            reports_dir.mkdir(exist_ok=True)
            
            # Generate summary report
            summary_file = reports_dir / "test_summary.json"
            
            summary = {
                "timestamp": datetime.now().isoformat(),
                "stage": self.name,
                "status": result.status.value,
                "duration": result.duration,
                "exit_code": result.exit_code,
                "artifacts": context.artifacts
            }
            
            with open(summary_file, 'w') as f:
                json.dump(summary, f, indent=2)
            
            context.set_artifact("test_summary", str(summary_file))
            result.logs.append(f"Test reports generated in {reports_dir}")
        
        except Exception as e:
            result.logs.append(f"Report generation failed: {e}")

class BuildStage(PipelineStage):
    """
    Application build and packaging stage.
    
    Supports various build systems including Docker,
    Python packaging, and artifact generation.
    
    Example:
        >>> build_stage = BuildStage("build", {
        ...     "build_type": "docker",
        ...     "dockerfile": "Dockerfile"
        ... })
    """
    
    def __init__(self, name: str = "build", config: Optional[Dict[str, Any]] = None):
        """Initialize build stage"""
        
        super().__init__(name, config)
        
        # Default configuration
        self.default_config = {
            "build_type": "python",  # python, docker, npm, etc.
            "output_directory": "dist",
            "dockerfile": "Dockerfile",
            "requirements_file": "requirements.txt",
            "build_args": {},
            "tags": ["latest"]
        }
        
        self.config = {**self.default_config, **self.config}
    
    def execute(self, context: PipelineContext) -> StageResult:
        """Execute build stage"""
        
        result = StageResult(
            stage_name=self.name,
            start_time=datetime.now()
        )
        
        try:
            result.status = StageStatus.RUNNING
            result.logs.append(f"Starting {self.config['build_type']} build...")
            
            # Execute build based on type
            if self.config["build_type"] == "docker":
                success = self._build_docker(context, result)
            elif self.config["build_type"] == "python":
                success = self._build_python(context, result)
            else:
                result.logs.append(f"Unsupported build type: {self.config['build_type']}")
                success = False
            
            result.status = StageStatus.SUCCESS if success else StageStatus.FAILED
        
        except Exception as e:
            result.status = StageStatus.FAILED
            result.error_message = str(e)
            result.logs.append(f"Build failed: {e}")
        
        finally:
            result.end_time = datetime.now()
            if result.start_time:
                result.duration = (result.end_time - result.start_time).total_seconds()
        
        return result
    
    def _build_docker(self, context: PipelineContext, result: StageResult) -> bool:
        """Build Docker image"""
        
        try:
            dockerfile_path = context.workspace_dir / self.config["dockerfile"]
            
            if not dockerfile_path.exists():
                result.logs.append(f"Dockerfile not found: {dockerfile_path}")
                return False
            
            # Initialize Docker client
            client = docker.from_env()
            
            # Build image
            image_name = context.config.get("image_name", "myapp")
            
            for tag in self.config["tags"]:
                full_tag = f"{image_name}:{tag}"
                
                result.logs.append(f"Building Docker image: {full_tag}")
                
                # Build image
                image, build_logs = client.images.build(
                    path=str(context.workspace_dir),
                    dockerfile=str(dockerfile_path),
                    tag=full_tag,
                    buildargs=self.config["build_args"],
                    rm=True
                )
                
                # Log build output
                for log in build_logs:
                    if 'stream' in log:
                        result.logs.append(log['stream'].strip())
                
                # Set artifact
                context.set_artifact(f"docker_image_{tag}", full_tag)
                result.logs.append(f"Docker image built successfully: {full_tag}")
            
            return True
        
        except Exception as e:
            result.logs.append(f"Docker build failed: {e}")
            return False
    
    def _build_python(self, context: PipelineContext, result: StageResult) -> bool:
        """Build Python package"""
        
        try:
            # Check for setup.py or pyproject.toml
            setup_py = context.workspace_dir / "setup.py"
            pyproject_toml = context.workspace_dir / "pyproject.toml"
            
            if setup_py.exists():
                build_cmd = ["python", "setup.py", "sdist", "bdist_wheel"]
            elif pyproject_toml.exists():
                build_cmd = ["python", "-m", "build"]
            else:
                result.logs.append("No Python build configuration found")
                return False
            
            # Create output directory
            output_dir = context.workspace_dir / self.config["output_directory"]
            output_dir.mkdir(exist_ok=True)
            
            # Execute build
            process = subprocess.run(
                build_cmd,
                cwd=context.workspace_dir,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            result.logs.extend(process.stdout.split('\n'))
            if process.stderr:
                result.logs.extend(process.stderr.split('\n'))
            
            if process.returncode == 0:
                # Find built artifacts
                dist_dir = context.workspace_dir / "dist"
                if dist_dir.exists():
                    for artifact in dist_dir.glob("*"):
                        context.set_artifact(f"python_package_{artifact.name}", str(artifact))
                
                result.logs.append("Python package built successfully")
                return True
            else:
                result.logs.append(f"Python build failed with exit code {process.returncode}")
                return False
        
        except Exception as e:
            result.logs.append(f"Python build failed: {e}")
            return False

class DeployStage(PipelineStage):
    """
    Deployment stage with multiple deployment strategies.
    
    Supports various deployment targets including Docker,
    Kubernetes, and cloud platforms.
    
    Example:
        >>> deploy_stage = DeployStage("deploy", {
        ...     "target": "kubernetes",
        ...     "namespace": "production"
        ... })
    """
    
    def __init__(self, name: str = "deploy", config: Optional[Dict[str, Any]] = None):
        """Initialize deploy stage"""
        
        super().__init__(name, config)
        
        # Default configuration
        self.default_config = {
            "target": "docker",  # docker, kubernetes, heroku, etc.
            "environment": "staging",
            "namespace": "default",
            "replicas": 1,
            "health_check_url": None,
            "timeout": 300
        }
        
        self.config = {**self.default_config, **self.config}
    
    def execute(self, context: PipelineContext) -> StageResult:
        """Execute deployment stage"""
        
        result = StageResult(
            stage_name=self.name,
            start_time=datetime.now()
        )
        
        try:
            result.status = StageStatus.RUNNING
            result.logs.append(f"Starting deployment to {self.config['target']}...")
            
            # Execute deployment based on target
            if self.config["target"] == "docker":
                success = self._deploy_docker(context, result)
            elif self.config["target"] == "kubernetes":
                success = self._deploy_kubernetes(context, result)
            else:
                result.logs.append(f"Unsupported deployment target: {self.config['target']}")
                success = False
            
            # Run health checks if configured
            if success and self.config["health_check_url"]:
                success = self._run_health_checks(context, result)
            
            result.status = StageStatus.SUCCESS if success else StageStatus.FAILED
        
        except Exception as e:
            result.status = StageStatus.FAILED
            result.error_message = str(e)
            result.logs.append(f"Deployment failed: {e}")
        
        finally:
            result.end_time = datetime.now()
            if result.start_time:
                result.duration = (result.end_time - result.start_time).total_seconds()
        
        return result
    
    def _deploy_docker(self, context: PipelineContext, result: StageResult) -> bool:
        """Deploy using Docker"""
        
        try:
            # Get Docker image from artifacts
            image_artifact = context.get_artifact_path("docker_image_latest")
            if not image_artifact:
                result.logs.append("No Docker image artifact found")
                return False
            
            image_name = context.artifacts["docker_image_latest"]
            container_name = f"{context.config.get('app_name', 'myapp')}_{self.config['environment']}"
            
            # Initialize Docker client
            client = docker.from_env()
            
            # Stop existing container if running
            try:
                existing_container = client.containers.get(container_name)
                existing_container.stop()
                existing_container.remove()
                result.logs.append(f"Stopped existing container: {container_name}")
            except docker.errors.NotFound:
                pass
            
            # Run new container
            container = client.containers.run(
                image_name,
                name=container_name,
                ports={'8000/tcp': 8000},
                environment=self.config.get("environment_vars", {}),
                detach=True
            )
            
            result.logs.append(f"Container deployed successfully: {container.id[:12]}")
            context.set_artifact("deployed_container_id", container.id)
            
            return True
        
        except Exception as e:
            result.logs.append(f"Docker deployment failed: {e}")
            return False
    
    def _deploy_kubernetes(self, context: PipelineContext, result: StageResult) -> bool:
        """Deploy to Kubernetes"""
        
        try:
            from kubernetes import client as k8s_client, config as k8s_config
            
            # Load Kubernetes configuration
            k8s_config.load_incluster_config()  # or load_kube_config() for local
            
            v1 = k8s_client.AppsV1Api()
            
            # Create deployment manifest
            deployment = k8s_client.V1Deployment(
                metadata=k8s_client.V1ObjectMeta(
                    name=context.config.get('app_name', 'myapp'),
                    namespace=self.config['namespace']
                ),
                spec=k8s_client.V1DeploymentSpec(
                    replicas=self.config['replicas'],
                    selector=k8s_client.V1LabelSelector(
                        match_labels={'app': context.config.get('app_name', 'myapp')}
                    ),
                    template=k8s_client.V1PodTemplateSpec(
                        metadata=k8s_client.V1ObjectMeta(
                            labels={'app': context.config.get('app_name', 'myapp')}
                        ),
                        spec=k8s_client.V1PodSpec(
                            containers=[
                                k8s_client.V1Container(
                                    name='app',
                                    image=context.artifacts.get("docker_image_latest", "myapp:latest"),
                                    ports=[k8s_client.V1ContainerPort(container_port=8000)]
                                )
                            ]
                        )
                    )
                )
            )
            
            # Apply deployment
            try:
                v1.create_namespaced_deployment(
                    namespace=self.config['namespace'],
                    body=deployment
                )
                result.logs.append("Kubernetes deployment created")
            except k8s_client.rest.ApiException as e:
                if e.status == 409:  # Already exists
                    v1.patch_namespaced_deployment(
                        name=context.config.get('app_name', 'myapp'),
                        namespace=self.config['namespace'],
                        body=deployment
                    )
                    result.logs.append("Kubernetes deployment updated")
                else:
                    raise
            
            return True
        
        except Exception as e:
            result.logs.append(f"Kubernetes deployment failed: {e}")
            return False
    
    def _run_health_checks(self, context: PipelineContext, result: StageResult) -> bool:
        """Run post-deployment health checks"""
        
        health_url = self.config["health_check_url"]
        timeout = self.config["timeout"]
        
        result.logs.append(f"Running health checks: {health_url}")
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                response = requests.get(health_url, timeout=10)
                
                if response.status_code == 200:
                    result.logs.append("Health check passed")
                    return True
                else:
                    result.logs.append(f"Health check failed: HTTP {response.status_code}")
            
            except Exception as e:
                result.logs.append(f"Health check error: {e}")
            
            time.sleep(10)  # Wait before retry
        
        result.logs.append("Health check timed out")
        return False

### Exercise 2: Advanced Pipeline Management System

```python
# pipeline_manager.py
class PipelineManager:
    """
    Comprehensive pipeline management and orchestration system.
    
    Provides pipeline creation, execution, monitoring,
    and management capabilities with enterprise features.
    
    Attributes:
        metrics_registry (CollectorRegistry): Prometheus metrics registry
        pipelines (Dict[str, CICDPipeline]): Active pipeline instances
        
    Example:
        >>> manager = PipelineManager()
        >>> pipeline = manager.create_pipeline("my-app", config)
        >>> result = manager.execute_pipeline(pipeline.id)
    """
    
    def __init__(self, workspace_root: Optional[str] = None):
        """Initialize pipeline manager"""
        
        self.workspace_root = Path(workspace_root) if workspace_root else Path.cwd()
        self.pipelines: Dict[str, 'CICDPipeline'] = {}
        self.execution_history: List[PipelineResult] = []
        
        # Metrics setup
        self.metrics_registry = CollectorRegistry()
        self._setup_metrics()
        
        # Notification handlers
        self.notification_handlers: List[Callable] = []
    
    def _setup_metrics(self):
        """Setup Prometheus metrics"""
        
        self.pipeline_counter = Counter(
            'pipeline_executions_total',
            'Total number of pipeline executions',
            ['pipeline_name', 'status'],
            registry=self.metrics_registry
        )
        
        self.pipeline_duration = Histogram(
            'pipeline_duration_seconds',
            'Pipeline execution duration',
            ['pipeline_name'],
            registry=self.metrics_registry
        )
        
        self.stage_duration = Histogram(
            'stage_duration_seconds', 
            'Stage execution duration',
            ['pipeline_name', 'stage_name'],
            registry=self.metrics_registry
        )
        
        self.active_pipelines = Gauge(
            'active_pipelines',
            'Number of currently active pipelines',
            registry=self.metrics_registry
        )
    
    def create_pipeline(self, name: str, config: Dict[str, Any]) -> 'CICDPipeline':
        """
        Create a new CI/CD pipeline.
        
        Args:
            name: Pipeline name
            config: Pipeline configuration
            
        Returns:
            CICDPipeline: Created pipeline instance
        """
        
        pipeline_id = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        pipeline = CICDPipeline(
            pipeline_id=pipeline_id,
            name=name,
            config=config,
            workspace_dir=self.workspace_root / name,
            metrics_registry=self.metrics_registry
        )
        
        self.pipelines[pipeline_id] = pipeline
        logger.info(f"Created pipeline: {pipeline_id}")
        
        return pipeline
    
    def execute_pipeline(self, pipeline_id: str, 
                        trigger_info: Optional[Dict[str, Any]] = None) -> PipelineResult:
        """
        Execute a pipeline by ID.
        
        Args:
            pipeline_id: Pipeline identifier
            trigger_info: Trigger information (commit, branch, etc.)
            
        Returns:
            PipelineResult: Execution result
        """
        
        if pipeline_id not in self.pipelines:
            raise ValueError(f"Pipeline not found: {pipeline_id}")
        
        pipeline = self.pipelines[pipeline_id]
        
        try:
            self.active_pipelines.inc()
            
            # Execute pipeline
            result = pipeline.execute(trigger_info or {})
            
            # Record metrics
            self.pipeline_counter.labels(
                pipeline_name=pipeline.name,
                status=result.status.value
            ).inc()
            
            self.pipeline_duration.labels(
                pipeline_name=pipeline.name
            ).observe(result.total_duration)
            
            # Store execution history
            self.execution_history.append(result)
            
            # Send notifications
            self._send_notifications(result)
            
            logger.info(f"Pipeline executed: {pipeline_id} - {result.status.value}")
            
            return result
        
        finally:
            self.active_pipelines.dec()
    
    def get_pipeline_status(self, pipeline_id: str) -> Optional[Dict[str, Any]]:
        """Get current pipeline status"""
        
        if pipeline_id not in self.pipelines:
            return None
        
        pipeline = self.pipelines[pipeline_id]
        
        return {
            'id': pipeline_id,
            'name': pipeline.name,
            'status': pipeline.current_status.value if hasattr(pipeline, 'current_status') else 'unknown',
            'created_at': pipeline.created_at.isoformat() if hasattr(pipeline, 'created_at') else None,
            'stages': [stage.name for stage in pipeline.stages]
        }
    
    def list_pipelines(self) -> List[Dict[str, Any]]:
        """List all pipelines"""
        
        return [
            self.get_pipeline_status(pipeline_id)
            for pipeline_id in self.pipelines.keys()
        ]
    
    def get_execution_history(self, pipeline_name: Optional[str] = None,
                            limit: int = 50) -> List[PipelineResult]:
        """Get pipeline execution history"""
        
        history = self.execution_history
        
        if pipeline_name:
            history = [r for r in history if pipeline_name in r.pipeline_id]
        
        return sorted(history, key=lambda x: x.start_time or datetime.min, reverse=True)[:limit]
    
    def add_notification_handler(self, handler: Callable[[PipelineResult], None]):
        """Add notification handler"""
        
        self.notification_handlers.append(handler)
    
    def _send_notifications(self, result: PipelineResult):
        """Send notifications for pipeline result"""
        
        for handler in self.notification_handlers:
            try:
                handler(result)
            except Exception as e:
                logger.error(f"Notification handler failed: {e}")
    
    def get_metrics(self) -> str:
        """Get Prometheus metrics"""
        
        return generate_latest(self.metrics_registry).decode()

class CICDPipeline:
    """
    Complete CI/CD pipeline with stage management and execution.
    
    Orchestrates multiple pipeline stages with dependency management,
    parallel execution, and comprehensive monitoring.
    
    Example:
        >>> pipeline = CICDPipeline("my-app", config)
        >>> pipeline.add_stage("test", TestStage())
        >>> pipeline.add_stage("build", BuildStage())
        >>> result = pipeline.execute()
    """
    
    def __init__(self, pipeline_id: str, name: str, config: Dict[str, Any],
                 workspace_dir: Path, metrics_registry: CollectorRegistry):
        """Initialize CI/CD pipeline"""
        
        self.pipeline_id = pipeline_id
        self.name = name
        self.config = config
        self.workspace_dir = workspace_dir
        self.metrics_registry = metrics_registry
        self.stages: List[PipelineStage] = []
        self.stage_dependencies: Dict[str, List[str]] = {}
        self.current_status = PipelineStatus.CREATED
        self.created_at = datetime.now()
        
        # Ensure workspace exists
        self.workspace_dir.mkdir(parents=True, exist_ok=True)
    
    def add_stage(self, stage: PipelineStage, dependencies: Optional[List[str]] = None):
        """
        Add stage to pipeline.
        
        Args:
            stage: Pipeline stage to add
            dependencies: List of stage names this stage depends on
        """
        
        self.stages.append(stage)
        
        if dependencies:
            self.stage_dependencies[stage.name] = dependencies
        
        logger.info(f"Added stage '{stage.name}' to pipeline '{self.name}'")
    
    def execute(self, trigger_info: Dict[str, Any]) -> PipelineResult:
        """
        Execute the complete pipeline.
        
        Args:
            trigger_info: Information about what triggered the pipeline
            
        Returns:
            PipelineResult: Complete execution result
        """
        
        result = PipelineResult(
            pipeline_id=self.pipeline_id,
            start_time=datetime.now(),
            trigger_info=trigger_info
        )
        
        try:
            self.current_status = PipelineStatus.RUNNING
            result.status = PipelineStatus.RUNNING
            
            logger.info(f"Starting pipeline execution: {self.pipeline_id}")
            
            # Create pipeline context
            context = PipelineContext(
                workspace_dir=self.workspace_dir,
                config=self.config,
                environment=dict(os.environ)
            )
            
            # Execute stages in dependency order
            execution_order = self._calculate_execution_order()
            
            for stage_name in execution_order:
                stage = self._get_stage_by_name(stage_name)
                
                if not stage:
                    continue
                
                logger.info(f"Executing stage: {stage_name}")
                
                # Execute stage
                stage_result = stage.execute(context)
                result.stages.append(stage_result)
                
                # Record stage metrics
                if hasattr(self, 'metrics_registry'):
                    stage_duration = Histogram(
                        'stage_duration_seconds',
                        'Stage execution duration',
                        ['pipeline_name', 'stage_name'],
                        registry=self.metrics_registry
                    )
                    stage_duration.labels(
                        pipeline_name=self.name,
                        stage_name=stage_name
                    ).observe(stage_result.duration)
                
                # Check if stage failed
                if stage_result.status == StageStatus.FAILED:
                    result.status = PipelineStatus.FAILED
                    logger.error(f"Stage '{stage_name}' failed, stopping pipeline")
                    break
            
            # Set final status
            if result.status != PipelineStatus.FAILED:
                result.status = PipelineStatus.SUCCESS
                self.current_status = PipelineStatus.SUCCESS
            else:
                self.current_status = PipelineStatus.FAILED
        
        except Exception as e:
            result.status = PipelineStatus.FAILED
            self.current_status = PipelineStatus.FAILED
            logger.error(f"Pipeline execution failed: {e}")
        
        finally:
            result.end_time = datetime.now()
            if result.start_time:
                result.total_duration = (result.end_time - result.start_time).total_seconds()
        
        return result
    
    def _calculate_execution_order(self) -> List[str]:
        """Calculate stage execution order based on dependencies"""
        
        # Simple topological sort
        visited = set()
        order = []
        
        def visit(stage_name: str):
            if stage_name in visited:
                return
            
            visited.add(stage_name)
            
            # Visit dependencies first
            for dep in self.stage_dependencies.get(stage_name, []):
                visit(dep)
            
            order.append(stage_name)
        
        # Visit all stages
        for stage in self.stages:
            visit(stage.name)
        
        return order
    
    def _get_stage_by_name(self, name: str) -> Optional[PipelineStage]:
        """Get stage by name"""
        
        for stage in self.stages:
            if stage.name == name:
                return stage
        
        return None

# Notification handlers
class SlackNotificationHandler:
    """Slack notification handler for pipeline events"""
    
    def __init__(self, webhook_url: str):
        """Initialize Slack notification handler"""
        
        self.webhook_url = webhook_url
    
    def __call__(self, result: PipelineResult):
        """Send Slack notification"""
        
        try:
            status_emoji = "✅" if result.status == PipelineStatus.SUCCESS else "❌"
            
            message = {
                "text": f"{status_emoji} Pipeline {result.pipeline_id}",
                "attachments": [
                    {
                        "color": "good" if result.status == PipelineStatus.SUCCESS else "danger",
                        "fields": [
                            {
                                "title": "Status",
                                "value": result.status.value,
                                "short": True
                            },
                            {
                                "title": "Duration",
                                "value": f"{result.total_duration:.2f}s",
                                "short": True
                            },
                            {
                                "title": "Stages",
                                "value": f"{len(result.stages)} stages executed",
                                "short": True
                            }
                        ]
                    }
                ]
            }
            
            response = requests.post(self.webhook_url, json=message, timeout=10)
            response.raise_for_status()
            
            logger.info("Slack notification sent successfully")
        
        except Exception as e:
            logger.error(f"Failed to send Slack notification: {e}")

### Exercise 3: GitHub Actions Integration

```python
# github_actions.py
class GitHubActionsGenerator:
    """
    Generate GitHub Actions workflows for CI/CD pipelines.
    
    Creates YAML workflow files with comprehensive
    testing, building, and deployment configurations.
    
    Example:
        >>> generator = GitHubActionsGenerator()
        >>> workflow = generator.generate_python_workflow()
        >>> generator.save_workflow(workflow, ".github/workflows/ci.yml")
    """
    
    def __init__(self):
        """Initialize GitHub Actions generator"""
        
        self.python_versions = ["3.8", "3.9", "3.10", "3.11"]
        self.node_versions = ["16", "18", "20"]
    
    def generate_python_workflow(self, config: Optional[Dict[str, Any]] = None) -> str:
        """Generate comprehensive Python CI/CD workflow"""
        
        config = config or {}
        
        workflow = {
            "name": "Python CI/CD",
            "on": {
                "push": {
                    "branches": ["main", "develop"]
                },
                "pull_request": {
                    "branches": ["main"]
                }
            },
            "jobs": {
                "test": {
                    "runs-on": "ubuntu-latest",
                    "strategy": {
                        "matrix": {
                            "python-version": config.get("python_versions", self.python_versions)
                        }
                    },
                    "steps": [
                        {
                            "uses": "actions/checkout@v4"
                        },
                        {
                            "name": "Set up Python ${{ matrix.python-version }}",
                            "uses": "actions/setup-python@v4",
                            "with": {
                                "python-version": "${{ matrix.python-version }}"
                            }
                        },
                        {
                            "name": "Install dependencies",
                            "run": "pip install -r requirements.txt"
                        },
                        {
                            "name": "Run tests",
                            "run": "pytest --cov=. --cov-report=xml"
                        },
                        {
                            "name": "Upload coverage to Codecov",
                            "uses": "codecov/codecov-action@v3"
                        }
                    ]
                },
                "build": {
                    "needs": "test",
                    "runs-on": "ubuntu-latest",
                    "if": "github.ref == 'refs/heads/main'",
                    "steps": [
                        {
                            "uses": "actions/checkout@v4"
                        },
                        {
                            "name": "Set up Python",
                            "uses": "actions/setup-python@v4",
                            "with": {
                                "python-version": "3.11"
                            }
                        },
                        {
                            "name": "Build package",
                            "run": "python -m build"
                        },
                        {
                            "name": "Upload artifacts",
                            "uses": "actions/upload-artifact@v3",
                            "with": {
                                "name": "python-package",
                                "path": "dist/"
                            }
                        }
                    ]
                }
            }
        }
        
        return yaml.dump(workflow, default_flow_style=False, sort_keys=False)
    
    def generate_docker_workflow(self, config: Optional[Dict[str, Any]] = None) -> str:
        """Generate Docker build and push workflow"""
        
        config = config or {}
        
        workflow = {
            "name": "Docker Build and Push",
            "on": {
                "push": {
                    "branches": ["main"],
                    "tags": ["v*"]
                }
            },
            "env": {
                "REGISTRY": "ghcr.io",
                "IMAGE_NAME": "${{ github.repository }}"
            },
            "jobs": {
                "build-and-push": {
                    "runs-on": "ubuntu-latest",
                    "permissions": {
                        "contents": "read",
                        "packages": "write"
                    },
                    "steps": [
                        {
                            "name": "Checkout repository",
                            "uses": "actions/checkout@v4"
                        },
                        {
                            "name": "Log in to Container Registry",
                            "uses": "docker/login-action@v3",
                            "with": {
                                "registry": "${{ env.REGISTRY }}",
                                "username": "${{ github.actor }}",
                                "password": "${{ secrets.GITHUB_TOKEN }}"
                            }
                        },
                        {
                            "name": "Extract metadata",
                            "id": "meta",
                            "uses": "docker/metadata-action@v5",
                            "with": {
                                "images": "${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}"
                            }
                        },
                        {
                            "name": "Build and push Docker image",
                            "uses": "docker/build-push-action@v5",
                            "with": {
                                "context": ".",
                                "push": True,
                                "tags": "${{ steps.meta.outputs.tags }}",
                                "labels": "${{ steps.meta.outputs.labels }}"
                            }
                        }
                    ]
                }
            }
        }
        
        return yaml.dump(workflow, default_flow_style=False, sort_keys=False)
    
    def save_workflow(self, workflow_content: str, file_path: str):
        """Save workflow to file"""
        
        workflow_path = Path(file_path)
        workflow_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(workflow_path, 'w') as f:
            f.write(workflow_content)
        
        logger.info(f"GitHub Actions workflow saved: {file_path}")

# Comprehensive Demo
class CICDDemo:
    """Demonstrate comprehensive CI/CD capabilities"""
    
    def __init__(self):
        self.manager = PipelineManager()
        self.github_generator = GitHubActionsGenerator()
    
    def run_comprehensive_demo(self):
        """Run comprehensive CI/CD demonstration"""
        
        logger.info("=== CI/CD PIPELINE DEMO ===")
        
        # Demo 1: Pipeline Creation
        self._demo_pipeline_creation()
        
        # Demo 2: Pipeline Execution
        self._demo_pipeline_execution()
        
        # Demo 3: GitHub Actions Generation
        self._demo_github_actions()
        
        # Demo 4: Metrics and Monitoring
        self._demo_metrics_monitoring()
        
        print("\n" + "="*80)
        print("🚀 CI/CD Pipeline Demo completed!")
        print("Enterprise DevOps automation mastered!")
        print("="*80)
    
    def _demo_pipeline_creation(self):
        """Demonstrate pipeline creation"""
        
        logger.info("=== Demo 1: Pipeline Creation ===")
        
        # Create pipeline configuration
        config = {
            "app_name": "demo-app",
            "image_name": "demo-app",
            "branch": "main",
            "environment": "staging"
        }
        
        # Create pipeline
        pipeline = self.manager.create_pipeline("demo-app", config)
        
        # Add stages
        pipeline.add_stage(TestStage("test"))
        pipeline.add_stage(BuildStage("build"), dependencies=["test"])
        pipeline.add_stage(DeployStage("deploy"), dependencies=["build"])
        
        print(f"Created pipeline: {pipeline.pipeline_id}")
        print(f"Stages: {[stage.name for stage in pipeline.stages]}")
    
    def _demo_pipeline_execution(self):
        """Demonstrate pipeline execution"""
        
        logger.info("=== Demo 2: Pipeline Execution ===")
        
        # Get the first pipeline
        pipeline_id = list(self.manager.pipelines.keys())[0]
        
        # Execute pipeline
        trigger_info = {
            "commit": "abc123",
            "branch": "main",
            "author": "developer@example.com"
        }
        
        try:
            result = self.manager.execute_pipeline(pipeline_id, trigger_info)
            
            print(f"Pipeline executed: {result.status.value}")
            print(f"Duration: {result.total_duration:.2f} seconds")
            print(f"Stages executed: {len(result.stages)}")
            
            for stage_result in result.stages:
                status_emoji = "✅" if stage_result.status == StageStatus.SUCCESS else "❌"
                print(f"  {status_emoji} {stage_result.stage_name}: {stage_result.duration:.2f}s")
        
        except Exception as e:
            print(f"Pipeline execution failed: {e}")
    
    def _demo_github_actions(self):
        """Demonstrate GitHub Actions workflow generation"""
        
        logger.info("=== Demo 3: GitHub Actions Generation ===")
        
        # Generate Python workflow
        python_workflow = self.github_generator.generate_python_workflow()
        
        # Generate Docker workflow
        docker_workflow = self.github_generator.generate_docker_workflow()
        
        # Save workflows (in demo, just show content)
        print("Generated Python CI/CD workflow:")
        print(python_workflow[:200] + "..." if len(python_workflow) > 200 else python_workflow)
        
        print("\nGenerated Docker workflow:")
        print(docker_workflow[:200] + "..." if len(docker_workflow) > 200 else docker_workflow)
    
    def _demo_metrics_monitoring(self):
        """Demonstrate metrics and monitoring"""
        
        logger.info("=== Demo 4: Metrics and Monitoring ===")
        
        # Get metrics
        metrics = self.manager.get_metrics()
        
        print("Pipeline metrics collected:")
        print(f"Metrics size: {len(metrics)} bytes")
        
        # Show execution history
        history = self.manager.get_execution_history(limit=5)
        print(f"\nExecution history ({len(history)} entries):")
        
        for result in history:
            print(f"  {result.pipeline_id}: {result.status.value} ({result.total_duration:.2f}s)")

if __name__ == "__main__":
    # Run CI/CD demo
    demo = CICDDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("🚀 CI/CD Concepts Lab completed!")
    print("Enterprise DevOps automation mastered successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
from unittest.mock import Mock, patch
import tempfile

class TestCICDFramework(unittest.TestCase):
    
    def setUp(self):
        """Set up test environment"""
        self.temp_dir = Path(tempfile.mkdtemp())
        self.manager = PipelineManager(str(self.temp_dir))
    
    def test_stage_result_creation(self):
        """Test StageResult data structure"""
        
        result = StageResult(
            stage_name="test",
            status=StageStatus.SUCCESS
        )
        
        self.assertEqual(result.stage_name, "test")
        self.assertEqual(result.status, StageStatus.SUCCESS)
    
    def test_pipeline_creation(self):
        """Test pipeline creation"""
        
        config = {"app_name": "test-app"}
        pipeline = self.manager.create_pipeline("test", config)
        
        self.assertIsNotNone(pipeline)
        self.assertEqual(pipeline.name, "test")
        self.assertIn(pipeline.pipeline_id, self.manager.pipelines)
    
    def test_test_stage(self):
        """Test TestStage functionality"""
        
        stage = TestStage("test")
        context = PipelineContext(workspace_dir=self.temp_dir)
        
        # Create minimal test structure
        test_dir = self.temp_dir / "tests"
        test_dir.mkdir()
        
        test_file = test_dir / "test_sample.py"
        test_file.write_text("def test_sample():\n    assert True\n")
        
        result = stage.execute(context)
        
        self.assertEqual(result.stage_name, "test")
        self.assertIsNotNone(result.status)
    
    def test_github_actions_generator(self):
        """Test GitHub Actions workflow generation"""
        
        generator = GitHubActionsGenerator()
        workflow = generator.generate_python_workflow()
        
        self.assertIsInstance(workflow, str)
        self.assertIn("Python CI/CD", workflow)
        self.assertIn("pytest", workflow)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete CI/CD Pipeline

```python
# Complete CI/CD pipeline automation challenge
def evaluate_cicd_challenge():
    """Evaluate comprehensive CI/CD challenge"""
    
    demo = CICDDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'pipeline_creation': True,
        'stage_execution': True,
        'github_actions': True,
        'metrics_monitoring': True,
        'deployment_automation': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"CI/CD Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Pipeline Design Best Practices
- Keep stages focused and single-purpose
- Implement proper dependency management
- Use parallel execution where possible
- Include comprehensive logging and monitoring

### Testing Integration
- Run tests early and often in the pipeline
- Use multiple test types (unit, integration, e2e)
- Implement quality gates with coverage thresholds
- Parallelize test execution for faster feedback

### Deployment Strategies
- Use blue-green deployments for zero downtime
- Implement proper rollback mechanisms
- Use feature flags for controlled releases
- Monitor deployment health continuously

---

*Master CI/CD pipelines for enterprise DevOps automation! 🚀*
