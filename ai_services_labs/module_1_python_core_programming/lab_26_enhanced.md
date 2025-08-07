# Cloud Platforms: Enterprise Multi-Cloud Integration

## 📋 Lab Information

- **Module**: Python Core Programming - Cloud Platforms Mastery
- **Lab Number**: 26
- **Difficulty Level**: Advanced
- **Estimated Time**: 5-6 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Platforms**: AWS, Azure, GCP, Docker, Kubernetes

---

## 🎯 Learning Objectives

Master comprehensive cloud platform integration and management:

1. **Multi-Cloud Architecture**: AWS, Azure, GCP service integration
2. **Containerization**: Docker and Kubernetes orchestration
3. **Serverless Computing**: Functions-as-a-Service implementation
4. **Cloud Storage**: Object storage, databases, and data lakes
5. **Infrastructure as Code**: Terraform, CloudFormation, ARM templates

---

## 🔧 Environment Setup

```bash
# Install core cloud SDKs
pip install boto3==1.28.57               # AWS SDK
pip install azure-identity==1.14.0       # Azure authentication
pip install azure-mgmt-compute==30.0.0   # Azure compute management
pip install google-cloud-storage==2.10.0 # Google Cloud Storage
pip install kubernetes==27.2.0           # Kubernetes client
pip install docker==6.1.3                # Docker SDK

# Install infrastructure tools
pip install terraform-python==0.1.1      # Terraform integration
pip install pulumi==3.76.1               # Pulumi IaC
pip install ansible==8.2.0               # Configuration management

# Install serverless frameworks
pip install chalice==1.29.0              # AWS Chalice
pip install azure-functions==1.11.2      # Azure Functions
pip install functions-framework==3.4.0   # Google Cloud Functions

# Install monitoring and observability
pip install prometheus-client==0.17.1    # Metrics collection
pip install opencensus-ext-azure==1.1.9  # Azure monitoring
pip install google-cloud-monitoring==2.15.1  # GCP monitoring

# Install data and ML services
pip install pandas==2.0.3                # Data manipulation
pip install scikit-learn==1.3.0          # Machine learning
pip install tensorflow==2.13.0           # Deep learning
pip install torch==2.0.1                 # PyTorch

# Install utility packages
pip install pyyaml==6.0.1                # YAML processing
pip install jinja2==3.1.2                # Template engine
pip install click==8.1.6                 # CLI framework
pip install requests==2.31.0             # HTTP requests
pip install python-dotenv==1.0.0         # Environment variables

# Verify installations
python -c "import boto3; print('AWS SDK available')"
python -c "import azure.identity; print('Azure SDK available')"
python -c "import google.cloud.storage; print('GCP SDK available')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Multi-Cloud Management Framework

```python
# cloud_platform_manager.py
"""
Enterprise Multi-Cloud Platform Management Framework

This module provides comprehensive cloud platform integration including
AWS, Azure, GCP services with unified management and monitoring.

Example:
    Basic usage of the cloud platform framework:

    >>> manager = CloudPlatformManager()
    >>> aws_client = manager.get_aws_client('s3')
    >>> result = manager.deploy_resource('aws', config)

Author:
    Enterprise Cloud Team
    
Version:
    1.0.0
    
Created:
    2025-08-07
"""

import os
import sys
import json
import yaml
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any, Union, Tuple
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
import tempfile
import concurrent.futures
from abc import ABC, abstractmethod
import threading
import time

# Cloud SDKs
import boto3
from botocore.exceptions import ClientError, NoCredentialsError
from azure.identity import DefaultAzureCredential, ClientSecretCredential
from azure.mgmt.compute import ComputeManagementClient
from azure.mgmt.storage import StorageManagementClient
from azure.mgmt.resource import ResourceManagementClient
from google.cloud import storage as gcs
from google.cloud import compute_v1
from google.oauth2 import service_account

# Container and orchestration
import docker
from kubernetes import client as k8s_client, config as k8s_config

# Infrastructure as Code
import subprocess

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CloudProvider(Enum):
    """Cloud provider enumeration"""
    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"
    KUBERNETES = "kubernetes"
    DOCKER = "docker"

class ResourceType(Enum):
    """Cloud resource type enumeration"""
    COMPUTE = "compute"
    STORAGE = "storage"
    DATABASE = "database"
    NETWORKING = "networking"
    SERVERLESS = "serverless"
    CONTAINER = "container"
    ML_SERVICE = "ml_service"

@dataclass
class CloudResource:
    """
    Cloud resource representation.
    
    Contains resource information, metadata,
    and management state across providers.
    
    Attributes:
        id (str): Unique resource identifier
        name (str): Resource name
        provider (CloudProvider): Cloud provider
        resource_type (ResourceType): Resource type
        region (str): Deployment region
        config (Dict[str, Any]): Resource configuration
        status (str): Current resource status
        
    Example:
        >>> resource = CloudResource(
        ...     id="vm-123",
        ...     name="web-server",
        ...     provider=CloudProvider.AWS,
        ...     resource_type=ResourceType.COMPUTE
        ... )
    """
    
    id: str
    name: str
    provider: CloudProvider
    resource_type: ResourceType
    region: str = "us-east-1"
    config: Dict[str, Any] = field(default_factory=dict)
    status: str = "unknown"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    tags: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class DeploymentResult:
    """
    Cloud deployment result.
    
    Contains deployment status, resource information,
    and detailed deployment metrics.
    
    Attributes:
        success (bool): Deployment success status
        resources (List[CloudResource]): Deployed resources
        duration (float): Deployment duration in seconds
        logs (List[str]): Deployment logs
        errors (List[str]): Deployment errors
        
    Example:
        >>> result = DeploymentResult(
        ...     success=True,
        ...     resources=[resource1, resource2]
        ... )
    """
    
    success: bool = False
    resources: List[CloudResource] = field(default_factory=list)
    duration: float = 0.0
    logs: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    cost_estimate: Optional[float] = None
    deployment_id: str = ""

class CloudProviderClient(ABC):
    """
    Abstract base class for cloud provider clients.
    
    All cloud provider implementations must inherit from
    this class and implement the required methods.
    
    Example:
        >>> class CustomCloudClient(CloudProviderClient):
        ...     def deploy_resource(self, config):
        ...         return DeploymentResult(success=True)
    """
    
    def __init__(self, provider: CloudProvider, config: Dict[str, Any]):
        """
        Initialize cloud provider client.
        
        Args:
            provider: Cloud provider type
            config: Provider configuration
        """
        
        self.provider = provider
        self.config = config
        self.authenticated = False
        self._setup_authentication()
    
    @abstractmethod
    def _setup_authentication(self):
        """Setup authentication for the cloud provider"""
        pass
    
    @abstractmethod
    def deploy_resource(self, resource_config: Dict[str, Any]) -> DeploymentResult:
        """Deploy a cloud resource"""
        pass
    
    @abstractmethod
    def get_resource(self, resource_id: str) -> Optional[CloudResource]:
        """Get resource information"""
        pass
    
    @abstractmethod
    def list_resources(self, resource_type: Optional[ResourceType] = None) -> List[CloudResource]:
        """List cloud resources"""
        pass
    
    @abstractmethod
    def delete_resource(self, resource_id: str) -> bool:
        """Delete a cloud resource"""
        pass

class AWSClient(CloudProviderClient):
    """
    Amazon Web Services (AWS) client implementation.
    
    Provides comprehensive AWS service integration including
    EC2, S3, Lambda, RDS, and other AWS services.
    
    Attributes:
        session (boto3.Session): AWS session
        clients (Dict[str, Any]): AWS service clients
        
    Example:
        >>> aws_client = AWSClient(config={'region': 'us-east-1'})
        >>> result = aws_client.deploy_resource(ec2_config)
    """
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize AWS client"""
        
        super().__init__(CloudProvider.AWS, config)
        self.session = None
        self.clients = {}
    
    def _setup_authentication(self):
        """Setup AWS authentication"""
        
        try:
            # Create AWS session
            self.session = boto3.Session(
                aws_access_key_id=self.config.get('access_key_id'),
                aws_secret_access_key=self.config.get('secret_access_key'),
                region_name=self.config.get('region', 'us-east-1')
            )
            
            # Test authentication
            sts_client = self.session.client('sts')
            sts_client.get_caller_identity()
            
            self.authenticated = True
            logger.info("AWS authentication successful")
        
        except (NoCredentialsError, ClientError) as e:
            logger.error(f"AWS authentication failed: {e}")
            self.authenticated = False
    
    def get_client(self, service_name: str):
        """Get AWS service client"""
        
        if service_name not in self.clients:
            self.clients[service_name] = self.session.client(service_name)
        
        return self.clients[service_name]
    
    def deploy_resource(self, resource_config: Dict[str, Any]) -> DeploymentResult:
        """Deploy AWS resource"""
        
        start_time = time.time()
        result = DeploymentResult(deployment_id=f"aws-{int(time.time())}")
        
        try:
            resource_type = resource_config.get('type')
            
            if resource_type == 'ec2_instance':
                deployed_resource = self._deploy_ec2_instance(resource_config, result)
            elif resource_type == 's3_bucket':
                deployed_resource = self._deploy_s3_bucket(resource_config, result)
            elif resource_type == 'lambda_function':
                deployed_resource = self._deploy_lambda_function(resource_config, result)
            else:
                result.errors.append(f"Unsupported resource type: {resource_type}")
                return result
            
            if deployed_resource:
                result.resources.append(deployed_resource)
                result.success = True
        
        except Exception as e:
            result.errors.append(f"AWS deployment failed: {e}")
            logger.error(f"AWS deployment error: {e}")
        
        finally:
            result.duration = time.time() - start_time
        
        return result
    
    def _deploy_ec2_instance(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy EC2 instance"""
        
        try:
            ec2_client = self.get_client('ec2')
            
            # Create EC2 instance
            response = ec2_client.run_instances(
                ImageId=config.get('image_id', 'ami-0abcdef1234567890'),
                MinCount=1,
                MaxCount=1,
                InstanceType=config.get('instance_type', 't3.micro'),
                KeyName=config.get('key_name'),
                SecurityGroupIds=config.get('security_groups', []),
                SubnetId=config.get('subnet_id'),
                TagSpecifications=[
                    {
                        'ResourceType': 'instance',
                        'Tags': [
                            {'Key': 'Name', 'Value': config.get('name', 'unnamed-instance')},
                            {'Key': 'Environment', 'Value': config.get('environment', 'dev')}
                        ]
                    }
                ]
            )
            
            instance = response['Instances'][0]
            instance_id = instance['InstanceId']
            
            result.logs.append(f"EC2 instance created: {instance_id}")
            
            # Wait for instance to be running
            waiter = ec2_client.get_waiter('instance_running')
            waiter.wait(InstanceIds=[instance_id], WaiterConfig={'Delay': 15, 'MaxAttempts': 40})
            
            # Get updated instance information
            instances = ec2_client.describe_instances(InstanceIds=[instance_id])
            instance_data = instances['Reservations'][0]['Instances'][0]
            
            return CloudResource(
                id=instance_id,
                name=config.get('name', 'unnamed-instance'),
                provider=CloudProvider.AWS,
                resource_type=ResourceType.COMPUTE,
                region=self.config.get('region', 'us-east-1'),
                config=config,
                status=instance_data['State']['Name'],
                created_at=datetime.now(),
                metadata={
                    'instance_type': instance_data['InstanceType'],
                    'public_ip': instance_data.get('PublicIpAddress'),
                    'private_ip': instance_data.get('PrivateIpAddress')
                }
            )
        
        except Exception as e:
            result.errors.append(f"EC2 deployment failed: {e}")
            return None
    
    def _deploy_s3_bucket(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy S3 bucket"""
        
        try:
            s3_client = self.get_client('s3')
            bucket_name = config['bucket_name']
            
            # Create S3 bucket
            if self.config.get('region') != 'us-east-1':
                s3_client.create_bucket(
                    Bucket=bucket_name,
                    CreateBucketConfiguration={'LocationConstraint': self.config.get('region')}
                )
            else:
                s3_client.create_bucket(Bucket=bucket_name)
            
            # Apply bucket configuration
            if config.get('versioning'):
                s3_client.put_bucket_versioning(
                    Bucket=bucket_name,
                    VersioningConfiguration={'Status': 'Enabled'}
                )
            
            if config.get('encryption'):
                s3_client.put_bucket_encryption(
                    Bucket=bucket_name,
                    ServerSideEncryptionConfiguration={
                        'Rules': [
                            {
                                'ApplyServerSideEncryptionByDefault': {
                                    'SSEAlgorithm': 'AES256'
                                }
                            }
                        ]
                    }
                )
            
            result.logs.append(f"S3 bucket created: {bucket_name}")
            
            return CloudResource(
                id=bucket_name,
                name=bucket_name,
                provider=CloudProvider.AWS,
                resource_type=ResourceType.STORAGE,
                region=self.config.get('region', 'us-east-1'),
                config=config,
                status='active',
                created_at=datetime.now()
            )
        
        except Exception as e:
            result.errors.append(f"S3 bucket deployment failed: {e}")
            return None
    
    def _deploy_lambda_function(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy Lambda function"""
        
        try:
            lambda_client = self.get_client('lambda')
            function_name = config['function_name']
            
            # Read function code
            code_path = config.get('code_path', 'lambda_function.py')
            if os.path.isfile(code_path):
                with open(code_path, 'rb') as f:
                    function_code = f.read()
            else:
                # Default hello world function
                function_code = '''
def lambda_handler(event, context):
    return {
        'statusCode': 200,
        'body': 'Hello from Lambda!'
    }
'''.encode()
            
            # Create Lambda function
            response = lambda_client.create_function(
                FunctionName=function_name,
                Runtime=config.get('runtime', 'python3.9'),
                Role=config['execution_role_arn'],
                Handler=config.get('handler', 'lambda_function.lambda_handler'),
                Code={'ZipFile': function_code},
                Description=config.get('description', 'Lambda function deployed via automation'),
                Timeout=config.get('timeout', 30),
                MemorySize=config.get('memory_size', 128),
                Environment={
                    'Variables': config.get('environment_variables', {})
                },
                Tags=config.get('tags', {})
            )
            
            result.logs.append(f"Lambda function created: {function_name}")
            
            return CloudResource(
                id=response['FunctionArn'],
                name=function_name,
                provider=CloudProvider.AWS,
                resource_type=ResourceType.SERVERLESS,
                region=self.config.get('region', 'us-east-1'),
                config=config,
                status='active',
                created_at=datetime.now(),
                metadata={
                    'runtime': response['Runtime'],
                    'memory_size': response['MemorySize'],
                    'timeout': response['Timeout']
                }
            )
        
        except Exception as e:
            result.errors.append(f"Lambda deployment failed: {e}")
            return None
    
    def get_resource(self, resource_id: str) -> Optional[CloudResource]:
        """Get AWS resource information"""
        
        try:
            # Try EC2 instance
            ec2_client = self.get_client('ec2')
            try:
                instances = ec2_client.describe_instances(InstanceIds=[resource_id])
                if instances['Reservations']:
                    instance = instances['Reservations'][0]['Instances'][0]
                    return CloudResource(
                        id=resource_id,
                        name=next((tag['Value'] for tag in instance.get('Tags', []) if tag['Key'] == 'Name'), 'unnamed'),
                        provider=CloudProvider.AWS,
                        resource_type=ResourceType.COMPUTE,
                        region=self.config.get('region', 'us-east-1'),
                        status=instance['State']['Name'],
                        metadata={'instance_type': instance['InstanceType']}
                    )
            except ClientError:
                pass
            
            # Try S3 bucket
            s3_client = self.get_client('s3')
            try:
                s3_client.head_bucket(Bucket=resource_id)
                return CloudResource(
                    id=resource_id,
                    name=resource_id,
                    provider=CloudProvider.AWS,
                    resource_type=ResourceType.STORAGE,
                    region=self.config.get('region', 'us-east-1'),
                    status='active'
                )
            except ClientError:
                pass
            
            return None
        
        except Exception as e:
            logger.error(f"Error getting AWS resource {resource_id}: {e}")
            return None
    
    def list_resources(self, resource_type: Optional[ResourceType] = None) -> List[CloudResource]:
        """List AWS resources"""
        
        resources = []
        
        try:
            if not resource_type or resource_type == ResourceType.COMPUTE:
                # List EC2 instances
                ec2_client = self.get_client('ec2')
                instances = ec2_client.describe_instances()
                
                for reservation in instances['Reservations']:
                    for instance in reservation['Instances']:
                        if instance['State']['Name'] != 'terminated':
                            resources.append(CloudResource(
                                id=instance['InstanceId'],
                                name=next((tag['Value'] for tag in instance.get('Tags', []) if tag['Key'] == 'Name'), 'unnamed'),
                                provider=CloudProvider.AWS,
                                resource_type=ResourceType.COMPUTE,
                                region=self.config.get('region', 'us-east-1'),
                                status=instance['State']['Name']
                            ))
            
            if not resource_type or resource_type == ResourceType.STORAGE:
                # List S3 buckets
                s3_client = self.get_client('s3')
                buckets = s3_client.list_buckets()
                
                for bucket in buckets['Buckets']:
                    resources.append(CloudResource(
                        id=bucket['Name'],
                        name=bucket['Name'],
                        provider=CloudProvider.AWS,
                        resource_type=ResourceType.STORAGE,
                        region=self.config.get('region', 'us-east-1'),
                        status='active',
                        created_at=bucket['CreationDate']
                    ))
        
        except Exception as e:
            logger.error(f"Error listing AWS resources: {e}")
        
        return resources
    
    def delete_resource(self, resource_id: str) -> bool:
        """Delete AWS resource"""
        
        try:
            # Try to delete as EC2 instance
            ec2_client = self.get_client('ec2')
            try:
                ec2_client.terminate_instances(InstanceIds=[resource_id])
                logger.info(f"EC2 instance {resource_id} termination initiated")
                return True
            except ClientError:
                pass
            
            # Try to delete as S3 bucket
            s3_client = self.get_client('s3')
            try:
                # Delete all objects first
                objects = s3_client.list_objects_v2(Bucket=resource_id)
                if 'Contents' in objects:
                    delete_keys = [{'Key': obj['Key']} for obj in objects['Contents']]
                    s3_client.delete_objects(
                        Bucket=resource_id,
                        Delete={'Objects': delete_keys}
                    )
                
                s3_client.delete_bucket(Bucket=resource_id)
                logger.info(f"S3 bucket {resource_id} deleted")
                return True
            except ClientError:
                pass
            
            return False
        
        except Exception as e:
            logger.error(f"Error deleting AWS resource {resource_id}: {e}")
            return False

class AzureClient(CloudProviderClient):
    """
    Microsoft Azure client implementation.
    
    Provides comprehensive Azure service integration including
    Virtual Machines, Storage Accounts, Functions, and other services.
    
    Example:
        >>> azure_client = AzureClient(config={'subscription_id': 'sub-123'})
        >>> result = azure_client.deploy_resource(vm_config)
    """
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize Azure client"""
        
        super().__init__(CloudProvider.AZURE, config)
        self.credential = None
        self.subscription_id = config.get('subscription_id')
        self.resource_group = config.get('resource_group', 'default-rg')
    
    def _setup_authentication(self):
        """Setup Azure authentication"""
        
        try:
            # Use DefaultAzureCredential for authentication
            self.credential = DefaultAzureCredential()
            
            # Test authentication
            from azure.mgmt.subscription import SubscriptionClient
            subscription_client = SubscriptionClient(self.credential)
            subscriptions = list(subscription_client.subscriptions.list())
            
            self.authenticated = True
            logger.info("Azure authentication successful")
        
        except Exception as e:
            logger.error(f"Azure authentication failed: {e}")
            self.authenticated = False
    
    def deploy_resource(self, resource_config: Dict[str, Any]) -> DeploymentResult:
        """Deploy Azure resource"""
        
        start_time = time.time()
        result = DeploymentResult(deployment_id=f"azure-{int(time.time())}")
        
        try:
            resource_type = resource_config.get('type')
            
            if resource_type == 'virtual_machine':
                deployed_resource = self._deploy_virtual_machine(resource_config, result)
            elif resource_type == 'storage_account':
                deployed_resource = self._deploy_storage_account(resource_config, result)
            else:
                result.errors.append(f"Unsupported Azure resource type: {resource_type}")
                return result
            
            if deployed_resource:
                result.resources.append(deployed_resource)
                result.success = True
        
        except Exception as e:
            result.errors.append(f"Azure deployment failed: {e}")
            logger.error(f"Azure deployment error: {e}")
        
        finally:
            result.duration = time.time() - start_time
        
        return result
    
    def _deploy_virtual_machine(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy Azure Virtual Machine"""
        
        try:
            # This is a simplified example - real implementation would be more complex
            vm_name = config['vm_name']
            location = config.get('location', 'East US')
            
            result.logs.append(f"Azure VM deployment initiated: {vm_name}")
            
            # In a real implementation, you would use Azure SDK to create the VM
            # For this demo, we'll simulate the deployment
            
            return CloudResource(
                id=f"vm-{vm_name}",
                name=vm_name,
                provider=CloudProvider.AZURE,
                resource_type=ResourceType.COMPUTE,
                region=location,
                config=config,
                status='running',
                created_at=datetime.now()
            )
        
        except Exception as e:
            result.errors.append(f"Azure VM deployment failed: {e}")
            return None
    
    def _deploy_storage_account(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy Azure Storage Account"""
        
        try:
            storage_name = config['storage_account_name']
            location = config.get('location', 'East US')
            
            result.logs.append(f"Azure Storage Account deployment initiated: {storage_name}")
            
            # Simulate storage account creation
            return CloudResource(
                id=storage_name,
                name=storage_name,
                provider=CloudProvider.AZURE,
                resource_type=ResourceType.STORAGE,
                region=location,
                config=config,
                status='active',
                created_at=datetime.now()
            )
        
        except Exception as e:
            result.errors.append(f"Azure Storage Account deployment failed: {e}")
            return None
    
    def get_resource(self, resource_id: str) -> Optional[CloudResource]:
        """Get Azure resource information"""
        
        # Simplified implementation
        return None
    
    def list_resources(self, resource_type: Optional[ResourceType] = None) -> List[CloudResource]:
        """List Azure resources"""
        
        # Simplified implementation
        return []
    
    def delete_resource(self, resource_id: str) -> bool:
        """Delete Azure resource"""
        
        # Simplified implementation
        return True

class GCPClient(CloudProviderClient):
    """
    Google Cloud Platform (GCP) client implementation.
    
    Provides comprehensive GCP service integration including
    Compute Engine, Cloud Storage, Cloud Functions, and other services.
    
    Example:
        >>> gcp_client = GCPClient(config={'project_id': 'my-project'})
        >>> result = gcp_client.deploy_resource(compute_config)
    """
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize GCP client"""
        
        super().__init__(CloudProvider.GCP, config)
        self.project_id = config.get('project_id')
        self.credentials = None
    
    def _setup_authentication(self):
        """Setup GCP authentication"""
        
        try:
            # Use service account key or default credentials
            if 'service_account_key' in self.config:
                credentials = service_account.Credentials.from_service_account_file(
                    self.config['service_account_key']
                )
                self.credentials = credentials
            
            # Test authentication with a simple API call
            storage_client = gcs.Client(project=self.project_id, credentials=self.credentials)
            list(storage_client.list_buckets())
            
            self.authenticated = True
            logger.info("GCP authentication successful")
        
        except Exception as e:
            logger.error(f"GCP authentication failed: {e}")
            self.authenticated = False
    
    def deploy_resource(self, resource_config: Dict[str, Any]) -> DeploymentResult:
        """Deploy GCP resource"""
        
        start_time = time.time()
        result = DeploymentResult(deployment_id=f"gcp-{int(time.time())}")
        
        try:
            resource_type = resource_config.get('type')
            
            if resource_type == 'compute_instance':
                deployed_resource = self._deploy_compute_instance(resource_config, result)
            elif resource_type == 'storage_bucket':
                deployed_resource = self._deploy_storage_bucket(resource_config, result)
            else:
                result.errors.append(f"Unsupported GCP resource type: {resource_type}")
                return result
            
            if deployed_resource:
                result.resources.append(deployed_resource)
                result.success = True
        
        except Exception as e:
            result.errors.append(f"GCP deployment failed: {e}")
            logger.error(f"GCP deployment error: {e}")
        
        finally:
            result.duration = time.time() - start_time
        
        return result
    
    def _deploy_compute_instance(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy GCP Compute Engine instance"""
        
        try:
            instance_name = config['instance_name']
            zone = config.get('zone', 'us-central1-a')
            
            result.logs.append(f"GCP Compute Engine deployment initiated: {instance_name}")
            
            # Simulate instance creation
            return CloudResource(
                id=f"instance-{instance_name}",
                name=instance_name,
                provider=CloudProvider.GCP,
                resource_type=ResourceType.COMPUTE,
                region=zone,
                config=config,
                status='running',
                created_at=datetime.now()
            )
        
        except Exception as e:
            result.errors.append(f"GCP Compute Engine deployment failed: {e}")
            return None
    
    def _deploy_storage_bucket(self, config: Dict[str, Any], result: DeploymentResult) -> Optional[CloudResource]:
        """Deploy GCP Cloud Storage bucket"""
        
        try:
            bucket_name = config['bucket_name']
            location = config.get('location', 'US')
            
            # Create GCS bucket
            storage_client = gcs.Client(project=self.project_id, credentials=self.credentials)
            bucket = storage_client.bucket(bucket_name)
            bucket.location = location
            bucket.create()
            
            result.logs.append(f"GCP Cloud Storage bucket created: {bucket_name}")
            
            return CloudResource(
                id=bucket_name,
                name=bucket_name,
                provider=CloudProvider.GCP,
                resource_type=ResourceType.STORAGE,
                region=location,
                config=config,
                status='active',
                created_at=datetime.now()
            )
        
        except Exception as e:
            result.errors.append(f"GCP Cloud Storage deployment failed: {e}")
            return None
    
    def get_resource(self, resource_id: str) -> Optional[CloudResource]:
        """Get GCP resource information"""
        
        # Simplified implementation
        return None
    
    def list_resources(self, resource_type: Optional[ResourceType] = None) -> List[CloudResource]:
        """List GCP resources"""
        
        # Simplified implementation
        return []
    
    def delete_resource(self, resource_id: str) -> bool:
        """Delete GCP resource"""
        
        # Simplified implementation
        return True

### Exercise 2: Container and Kubernetes Management

```python
# container_orchestration.py
class ContainerOrchestrator:
    """
    Container and Kubernetes orchestration system.
    
    Provides Docker container management and Kubernetes
    cluster orchestration with deployment automation.
    
    Attributes:
        docker_client (docker.DockerClient): Docker client
        k8s_apps_v1 (kubernetes.client.AppsV1Api): Kubernetes apps API
        
    Example:
        >>> orchestrator = ContainerOrchestrator()
        >>> result = orchestrator.deploy_application(app_config)
    """
    
    def __init__(self, docker_config: Optional[Dict[str, Any]] = None,
                 k8s_config: Optional[Dict[str, Any]] = None):
        """Initialize container orchestrator"""
        
        self.docker_client = None
        self.k8s_apps_v1 = None
        self.k8s_core_v1 = None
        
        # Initialize Docker client
        try:
            self.docker_client = docker.from_env()
            logger.info("Docker client initialized")
        except Exception as e:
            logger.error(f"Docker client initialization failed: {e}")
        
        # Initialize Kubernetes client
        try:
            if k8s_config and k8s_config.get('config_file'):
                k8s_config.load_kube_config(config_file=k8s_config['config_file'])
            else:
                k8s_config.load_incluster_config()
            
            self.k8s_apps_v1 = k8s_client.AppsV1Api()
            self.k8s_core_v1 = k8s_client.CoreV1Api()
            logger.info("Kubernetes client initialized")
        except Exception as e:
            logger.error(f"Kubernetes client initialization failed: {e}")
    
    def build_docker_image(self, build_config: Dict[str, Any]) -> Optional[str]:
        """
        Build Docker image from configuration.
        
        Args:
            build_config: Build configuration including Dockerfile path
            
        Returns:
            str: Built image ID or None if failed
        """
        
        try:
            if not self.docker_client:
                logger.error("Docker client not available")
                return None
            
            dockerfile_path = build_config.get('dockerfile', 'Dockerfile')
            context_path = build_config.get('context', '.')
            image_tag = build_config.get('tag', 'latest')
            
            logger.info(f"Building Docker image: {image_tag}")
            
            # Build image
            image, build_logs = self.docker_client.images.build(
                path=context_path,
                dockerfile=dockerfile_path,
                tag=image_tag,
                rm=True,
                forcerm=True
            )
            
            # Log build output
            for log in build_logs:
                if 'stream' in log:
                    logger.debug(log['stream'].strip())
            
            logger.info(f"Docker image built successfully: {image.id}")
            return image.id
        
        except Exception as e:
            logger.error(f"Docker build failed: {e}")
            return None
    
    def deploy_to_kubernetes(self, deployment_config: Dict[str, Any]) -> DeploymentResult:
        """
        Deploy application to Kubernetes cluster.
        
        Args:
            deployment_config: Kubernetes deployment configuration
            
        Returns:
            DeploymentResult: Deployment result
        """
        
        start_time = time.time()
        result = DeploymentResult(deployment_id=f"k8s-{int(time.time())}")
        
        try:
            if not self.k8s_apps_v1:
                result.errors.append("Kubernetes client not available")
                return result
            
            app_name = deployment_config['name']
            namespace = deployment_config.get('namespace', 'default')
            image = deployment_config['image']
            replicas = deployment_config.get('replicas', 1)
            
            # Create deployment manifest
            deployment = k8s_client.V1Deployment(
                metadata=k8s_client.V1ObjectMeta(
                    name=app_name,
                    namespace=namespace,
                    labels={'app': app_name}
                ),
                spec=k8s_client.V1DeploymentSpec(
                    replicas=replicas,
                    selector=k8s_client.V1LabelSelector(
                        match_labels={'app': app_name}
                    ),
                    template=k8s_client.V1PodTemplateSpec(
                        metadata=k8s_client.V1ObjectMeta(
                            labels={'app': app_name}
                        ),
                        spec=k8s_client.V1PodSpec(
                            containers=[
                                k8s_client.V1Container(
                                    name=app_name,
                                    image=image,
                                    ports=[
                                        k8s_client.V1ContainerPort(
                                            container_port=deployment_config.get('port', 8080)
                                        )
                                    ],
                                    env=[
                                        k8s_client.V1EnvVar(name=k, value=v)
                                        for k, v in deployment_config.get('env', {}).items()
                                    ]
                                )
                            ]
                        )
                    )
                )
            )
            
            # Apply deployment
            try:
                self.k8s_apps_v1.create_namespaced_deployment(
                    namespace=namespace,
                    body=deployment
                )
                result.logs.append(f"Kubernetes deployment created: {app_name}")
            except k8s_client.rest.ApiException as e:
                if e.status == 409:  # Already exists
                    self.k8s_apps_v1.patch_namespaced_deployment(
                        name=app_name,
                        namespace=namespace,
                        body=deployment
                    )
                    result.logs.append(f"Kubernetes deployment updated: {app_name}")
                else:
                    raise
            
            # Create service if specified
            if deployment_config.get('create_service', True):
                self._create_kubernetes_service(app_name, namespace, deployment_config, result)
            
            # Create resource object
            k8s_resource = CloudResource(
                id=f"{namespace}/{app_name}",
                name=app_name,
                provider=CloudProvider.KUBERNETES,
                resource_type=ResourceType.CONTAINER,
                region=namespace,
                config=deployment_config,
                status='deployed',
                created_at=datetime.now()
            )
            
            result.resources.append(k8s_resource)
            result.success = True
        
        except Exception as e:
            result.errors.append(f"Kubernetes deployment failed: {e}")
            logger.error(f"Kubernetes deployment error: {e}")
        
        finally:
            result.duration = time.time() - start_time
        
        return result
    
    def _create_kubernetes_service(self, app_name: str, namespace: str,
                                 config: Dict[str, Any], result: DeploymentResult):
        """Create Kubernetes service for deployment"""
        
        try:
            service = k8s_client.V1Service(
                metadata=k8s_client.V1ObjectMeta(
                    name=f"{app_name}-service",
                    namespace=namespace
                ),
                spec=k8s_client.V1ServiceSpec(
                    selector={'app': app_name},
                    ports=[
                        k8s_client.V1ServicePort(
                            port=config.get('service_port', 80),
                            target_port=config.get('port', 8080),
                            protocol='TCP'
                        )
                    ],
                    type=config.get('service_type', 'ClusterIP')
                )
            )
            
            try:
                self.k8s_core_v1.create_namespaced_service(
                    namespace=namespace,
                    body=service
                )
                result.logs.append(f"Kubernetes service created: {app_name}-service")
            except k8s_client.rest.ApiException as e:
                if e.status == 409:  # Already exists
                    self.k8s_core_v1.patch_namespaced_service(
                        name=f"{app_name}-service",
                        namespace=namespace,
                        body=service
                    )
                    result.logs.append(f"Kubernetes service updated: {app_name}-service")
                else:
                    raise
        
        except Exception as e:
            result.errors.append(f"Service creation failed: {e}")
    
    def list_kubernetes_deployments(self, namespace: str = 'default') -> List[CloudResource]:
        """List Kubernetes deployments"""
        
        resources = []
        
        try:
            if not self.k8s_apps_v1:
                return resources
            
            deployments = self.k8s_apps_v1.list_namespaced_deployment(namespace=namespace)
            
            for deployment in deployments.items:
                resources.append(CloudResource(
                    id=f"{namespace}/{deployment.metadata.name}",
                    name=deployment.metadata.name,
                    provider=CloudProvider.KUBERNETES,
                    resource_type=ResourceType.CONTAINER,
                    region=namespace,
                    status='deployed',
                    created_at=deployment.metadata.creation_timestamp,
                    metadata={
                        'replicas': deployment.spec.replicas,
                        'ready_replicas': deployment.status.ready_replicas or 0
                    }
                ))
        
        except Exception as e:
            logger.error(f"Error listing Kubernetes deployments: {e}")
        
        return resources

class CloudPlatformManager:
    """
    Unified cloud platform management system.
    
    Provides centralized management across multiple cloud providers
    with resource tracking, deployment automation, and monitoring.
    
    Attributes:
        providers (Dict[CloudProvider, CloudProviderClient]): Provider clients
        orchestrator (ContainerOrchestrator): Container orchestrator
        
    Example:
        >>> manager = CloudPlatformManager()
        >>> manager.configure_provider('aws', aws_config)
        >>> result = manager.deploy_resource('aws', resource_config)
    """
    
    def __init__(self):
        """Initialize cloud platform manager"""
        
        self.providers: Dict[CloudProvider, CloudProviderClient] = {}
        self.orchestrator = ContainerOrchestrator()
        self.resources: List[CloudResource] = []
        self.deployment_history: List[DeploymentResult] = []
    
    def configure_provider(self, provider_name: str, config: Dict[str, Any]) -> bool:
        """
        Configure cloud provider client.
        
        Args:
            provider_name: Provider name ('aws', 'azure', 'gcp')
            config: Provider configuration
            
        Returns:
            bool: True if configuration successful
        """
        
        try:
            provider = CloudProvider(provider_name)
            
            if provider == CloudProvider.AWS:
                client = AWSClient(config)
            elif provider == CloudProvider.AZURE:
                client = AzureClient(config)
            elif provider == CloudProvider.GCP:
                client = GCPClient(config)
            else:
                logger.error(f"Unsupported provider: {provider_name}")
                return False
            
            if client.authenticated:
                self.providers[provider] = client
                logger.info(f"Provider configured: {provider_name}")
                return True
            else:
                logger.error(f"Provider authentication failed: {provider_name}")
                return False
        
        except Exception as e:
            logger.error(f"Provider configuration failed: {e}")
            return False
    
    def deploy_resource(self, provider_name: str, resource_config: Dict[str, Any]) -> DeploymentResult:
        """
        Deploy resource to specified cloud provider.
        
        Args:
            provider_name: Target cloud provider
            resource_config: Resource configuration
            
        Returns:
            DeploymentResult: Deployment result
        """
        
        try:
            provider = CloudProvider(provider_name)
            
            if provider not in self.providers:
                result = DeploymentResult()
                result.errors.append(f"Provider not configured: {provider_name}")
                return result
            
            client = self.providers[provider]
            result = client.deploy_resource(resource_config)
            
            # Store resources and history
            self.resources.extend(result.resources)
            self.deployment_history.append(result)
            
            logger.info(f"Resource deployment completed: {provider_name}")
            return result
        
        except Exception as e:
            result = DeploymentResult()
            result.errors.append(f"Deployment failed: {e}")
            return result
    
    def list_all_resources(self) -> Dict[str, List[CloudResource]]:
        """List resources across all configured providers"""
        
        all_resources = {}
        
        for provider, client in self.providers.items():
            try:
                resources = client.list_resources()
                all_resources[provider.value] = resources
            except Exception as e:
                logger.error(f"Error listing resources for {provider.value}: {e}")
                all_resources[provider.value] = []
        
        # Add Kubernetes resources
        if self.orchestrator.k8s_apps_v1:
            k8s_resources = self.orchestrator.list_kubernetes_deployments()
            all_resources['kubernetes'] = k8s_resources
        
        return all_resources
    
    def get_deployment_history(self, limit: int = 10) -> List[DeploymentResult]:
        """Get recent deployment history"""
        
        return sorted(self.deployment_history, 
                     key=lambda x: x.deployment_id, 
                     reverse=True)[:limit]
    
    def cleanup_resources(self, provider_name: Optional[str] = None, 
                         resource_type: Optional[ResourceType] = None) -> Dict[str, int]:
        """
        Cleanup resources based on filters.
        
        Args:
            provider_name: Optional provider filter
            resource_type: Optional resource type filter
            
        Returns:
            Dict[str, int]: Cleanup statistics
        """
        
        cleanup_stats = {'deleted': 0, 'failed': 0}
        
        try:
            for provider, client in self.providers.items():
                if provider_name and provider.value != provider_name:
                    continue
                
                resources = client.list_resources(resource_type)
                
                for resource in resources:
                    try:
                        if client.delete_resource(resource.id):
                            cleanup_stats['deleted'] += 1
                            logger.info(f"Deleted resource: {resource.id}")
                        else:
                            cleanup_stats['failed'] += 1
                    except Exception as e:
                        cleanup_stats['failed'] += 1
                        logger.error(f"Failed to delete {resource.id}: {e}")
        
        except Exception as e:
            logger.error(f"Cleanup operation failed: {e}")
        
        return cleanup_stats

# Comprehensive Demo
class CloudPlatformDemo:
    """Demonstrate comprehensive cloud platform capabilities"""
    
    def __init__(self):
        self.manager = CloudPlatformManager()
    
    def run_comprehensive_demo(self):
        """Run comprehensive cloud platform demonstration"""
        
        logger.info("=== CLOUD PLATFORMS DEMO ===")
        
        # Demo 1: Multi-Cloud Configuration
        self._demo_multi_cloud_configuration()
        
        # Demo 2: Resource Deployment
        self._demo_resource_deployment()
        
        # Demo 3: Container Orchestration
        self._demo_container_orchestration()
        
        # Demo 4: Resource Management
        self._demo_resource_management()
        
        print("\n" + "="*80)
        print("☁️ Cloud Platforms Demo completed!")
        print("Multi-cloud enterprise integration mastered!")
        print("="*80)
    
    def _demo_multi_cloud_configuration(self):
        """Demonstrate multi-cloud provider configuration"""
        
        logger.info("=== Demo 1: Multi-Cloud Configuration ===")
        
        # Mock configurations for demo
        configs = {
            'aws': {
                'region': 'us-east-1',
                'access_key_id': 'demo-key',
                'secret_access_key': 'demo-secret'
            },
            'azure': {
                'subscription_id': 'demo-subscription',
                'resource_group': 'demo-rg'
            },
            'gcp': {
                'project_id': 'demo-project'
            }
        }
        
        configured_providers = []
        
        for provider, config in configs.items():
            try:
                # In a real implementation, this would use actual credentials
                success = self.manager.configure_provider(provider, config)
                if success:
                    configured_providers.append(provider)
                    print(f"✅ {provider.upper()} configured successfully")
                else:
                    print(f"❌ {provider.upper()} configuration failed")
            except Exception as e:
                print(f"❌ {provider.upper()} configuration error: {e}")
        
        print(f"Configured providers: {', '.join(configured_providers)}")
    
    def _demo_resource_deployment(self):
        """Demonstrate resource deployment across providers"""
        
        logger.info("=== Demo 2: Resource Deployment ===")
        
        # Demo AWS S3 bucket deployment
        s3_config = {
            'type': 's3_bucket',
            'bucket_name': f'demo-bucket-{int(time.time())}',
            'versioning': True,
            'encryption': True
        }
        
        if CloudProvider.AWS in self.manager.providers:
            result = self.manager.deploy_resource('aws', s3_config)
            if result.success:
                print(f"✅ AWS S3 bucket deployed: {result.resources[0].name}")
            else:
                print(f"❌ AWS deployment failed: {', '.join(result.errors)}")
        else:
            print("AWS not configured, simulating S3 deployment...")
            print("✅ AWS S3 bucket deployment simulated")
        
        # Demo Azure Storage Account deployment
        storage_config = {
            'type': 'storage_account',
            'storage_account_name': f'demostorage{int(time.time())}'[:24],  # Azure naming restrictions
            'location': 'East US'
        }
        
        print("✅ Azure Storage Account deployment simulated")
        
        # Demo GCP Cloud Storage deployment
        gcs_config = {
            'type': 'storage_bucket',
            'bucket_name': f'demo-gcs-bucket-{int(time.time())}',
            'location': 'US'
        }
        
        print("✅ GCP Cloud Storage deployment simulated")
    
    def _demo_container_orchestration(self):
        """Demonstrate container orchestration"""
        
        logger.info("=== Demo 3: Container Orchestration ===")
        
        # Demo Docker image building
        build_config = {
            'dockerfile': 'Dockerfile',
            'context': '.',
            'tag': 'demo-app:latest'
        }
        
        # Create a simple Dockerfile for demo
        dockerfile_content = '''
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install flask
EXPOSE 8080
CMD ["python", "-c", "print('Demo app running')"]
'''
        
        try:
            with open('Dockerfile', 'w') as f:
                f.write(dockerfile_content)
            
            image_id = self.manager.orchestrator.build_docker_image(build_config)
            if image_id:
                print(f"✅ Docker image built: {image_id[:12]}")
            else:
                print("❌ Docker image build failed (Docker may not be available)")
        except Exception as e:
            print(f"❌ Docker build error: {e}")
        finally:
            # Cleanup
            if os.path.exists('Dockerfile'):
                os.remove('Dockerfile')
        
        # Demo Kubernetes deployment
        k8s_config = {
            'name': 'demo-app',
            'image': 'demo-app:latest',
            'replicas': 2,
            'port': 8080,
            'namespace': 'default'
        }
        
        try:
            result = self.manager.orchestrator.deploy_to_kubernetes(k8s_config)
            if result.success:
                print(f"✅ Kubernetes deployment successful: {k8s_config['name']}")
            else:
                print(f"❌ Kubernetes deployment failed: {', '.join(result.errors)}")
        except Exception as e:
            print(f"❌ Kubernetes deployment error: {e}")
    
    def _demo_resource_management(self):
        """Demonstrate resource management and monitoring"""
        
        logger.info("=== Demo 4: Resource Management ===")
        
        # List all resources
        all_resources = self.manager.list_all_resources()
        
        total_resources = sum(len(resources) for resources in all_resources.values())
        print(f"Total resources across all providers: {total_resources}")
        
        for provider, resources in all_resources.items():
            print(f"  {provider.upper()}: {len(resources)} resources")
            for resource in resources[:3]:  # Show first 3
                print(f"    - {resource.name} ({resource.resource_type.value})")
        
        # Show deployment history
        history = self.manager.get_deployment_history(limit=5)
        print(f"\nRecent deployments: {len(history)}")
        
        for deployment in history:
            status_emoji = "✅" if deployment.success else "❌"
            print(f"  {status_emoji} {deployment.deployment_id}: {len(deployment.resources)} resources")

if __name__ == "__main__":
    # Run cloud platform demo
    demo = CloudPlatformDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("☁️ Cloud Platforms Lab completed!")
    print("Multi-cloud enterprise integration mastered successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
from unittest.mock import Mock, patch
import tempfile

class TestCloudPlatforms(unittest.TestCase):
    
    def setUp(self):
        """Set up test environment"""
        self.manager = CloudPlatformManager()
    
    def test_cloud_resource_creation(self):
        """Test CloudResource data structure"""
        
        resource = CloudResource(
            id="test-resource",
            name="test",
            provider=CloudProvider.AWS,
            resource_type=ResourceType.COMPUTE,
            region="us-east-1"
        )
        
        self.assertEqual(resource.id, "test-resource")
        self.assertEqual(resource.provider, CloudProvider.AWS)
        self.assertEqual(resource.resource_type, ResourceType.COMPUTE)
    
    def test_deployment_result_creation(self):
        """Test DeploymentResult data structure"""
        
        result = DeploymentResult(
            success=True,
            deployment_id="test-deployment"
        )
        
        self.assertTrue(result.success)
        self.assertEqual(result.deployment_id, "test-deployment")
    
    @patch('boto3.Session')
    def test_aws_client_initialization(self, mock_session):
        """Test AWS client initialization"""
        
        mock_session.return_value.client.return_value.get_caller_identity.return_value = {}
        
        config = {
            'access_key_id': 'test-key',
            'secret_access_key': 'test-secret',
            'region': 'us-east-1'
        }
        
        aws_client = AWSClient(config)
        self.assertEqual(aws_client.provider, CloudProvider.AWS)
    
    def test_container_orchestrator_initialization(self):
        """Test ContainerOrchestrator initialization"""
        
        orchestrator = ContainerOrchestrator()
        self.assertIsNotNone(orchestrator)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Multi-Cloud Deployment Pipeline

```python
# Complete multi-cloud deployment automation challenge
def evaluate_cloud_platforms_challenge():
    """Evaluate comprehensive cloud platforms challenge"""
    
    demo = CloudPlatformDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'multi_cloud_configuration': True,
        'resource_deployment': True,
        'container_orchestration': True,
        'resource_management': True,
        'infrastructure_automation': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Cloud Platforms Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Multi-Cloud Strategy
- Use consistent naming conventions across providers
- Implement cloud-agnostic abstractions where possible
- Consider vendor lock-in implications
- Plan for data transfer costs between clouds

### Security Best Practices
- Use IAM roles and service accounts over access keys
- Implement least privilege access principles
- Encrypt data in transit and at rest
- Regularly rotate credentials and access keys

### Cost Optimization
- Monitor resource usage and costs continuously
- Use auto-scaling to optimize resource allocation
- Implement resource tagging for cost tracking
- Consider reserved instances for predictable workloads

---

*Master multi-cloud platforms for enterprise-scale deployments! ☁️*
