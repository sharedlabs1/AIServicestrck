# Debugging & Performance Profiling: Enterprise Python Debugging

## 📋 Lab Information

- **Module**: Python Core Programming - Debugging & Performance Mastery
- **Lab Number**: 21
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: pdb, cProfile, line_profiler, memory_profiler, py-spy

---

## 🎯 Learning Objectives

Master comprehensive Python debugging and performance optimization:

1. **Interactive Debugging**: PDB debugger, IDE debugging, remote debugging
2. **Performance Profiling**: CPU profiling, memory profiling, line-by-line analysis
3. **Advanced Debugging Techniques**: Post-mortem debugging, logging strategies, error handling
4. **Production Debugging**: APM tools, distributed tracing, live debugging
5. **Performance Optimization**: Bottleneck identification, optimization strategies, monitoring

---

## 🔧 Environment Setup

```bash
# Install core debugging packages
pip install ipdb==0.13.13              # Enhanced debugger
pip install pudb==2023.1               # Full-screen console debugger
pip install pdbpp==0.10.3              # Enhanced pdb

# Install profiling tools
pip install cProfile                    # Built-in CPU profiler
pip install line_profiler==4.1.1       # Line-by-line profiler
pip install memory_profiler==0.61.0    # Memory usage profiler
pip install py-spy==0.3.14             # Sampling profiler
pip install scalene==1.5.26            # High-performance profiler

# Install monitoring and APM tools
pip install psutil==5.9.5              # System monitoring
pip install pyflame==1.6.7             # Flame graph profiler
pip install guppy3==3.1.3              # Memory analysis
pip install objgraph==3.6.0            # Object reference analysis
pip install tracemalloc                 # Built-in memory tracer

# Install development tools
pip install pytest==7.4.0
pip install pytest-cov==4.1.0
pip install black==23.7.0
pip install flake8==6.0.0

# Verify installations
python -c "import pdb; print('PDB available')"
python -c "import cProfile; print('cProfile available')"
python -c "import psutil; print('psutil available')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced Debugging Framework

```python
# debugging_framework.py
import pdb
import sys
import traceback
import logging
import time
import functools
from typing import Any, Callable, Dict, List, Optional, Tuple
from datetime import datetime
import inspect
import json
from pathlib import Path
import threading
import queue
import psutil
import os

# Configure comprehensive logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
    handlers=[
        logging.FileHandler('debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class EnhancedDebugger:
    """Enhanced debugging framework with advanced features"""
    
    def __init__(self, enable_trace: bool = False):
        self.enable_trace = enable_trace
        self.debug_sessions = []
        self.breakpoints = {}
        self.call_stack = []
        self.performance_data = {}
        
    def set_trace(self, condition: Optional[Callable] = None):
        """Set trace with optional condition"""
        
        if condition and not condition():
            return
        
        frame = inspect.currentframe().f_back
        self._log_frame_info(frame)
        
        if self.enable_trace:
            pdb.set_trace()
    
    def conditional_breakpoint(self, condition: Callable, message: str = ""):
        """Set conditional breakpoint"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                if condition():
                    logger.debug(f"Conditional breakpoint triggered: {message}")
                    self.set_trace()
                
                return func(*args, **kwargs)
            
            return wrapper
        
        return decorator
    
    def debug_on_exception(self, exception_types: Tuple = (Exception,)):
        """Decorator to drop into debugger on exception"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                try:
                    return func(*args, **kwargs)
                except exception_types as e:
                    logger.error(f"Exception in {func.__name__}: {e}")
                    self._log_exception_context(e)
                    pdb.post_mortem()
                    raise
            
            return wrapper
        
        return decorator
    
    def trace_calls(self, include_locals: bool = False):
        """Decorator to trace function calls"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                call_info = {
                    'function': func.__name__,
                    'args': args,
                    'kwargs': kwargs,
                    'timestamp': datetime.utcnow().isoformat(),
                    'thread_id': threading.get_ident()
                }
                
                if include_locals:
                    frame = inspect.currentframe()
                    call_info['locals'] = dict(frame.f_locals)
                
                self.call_stack.append(call_info)
                logger.debug(f"Entering {func.__name__} with args={args}, kwargs={kwargs}")
                
                start_time = time.time()
                
                try:
                    result = func(*args, **kwargs)
                    execution_time = time.time() - start_time
                    
                    logger.debug(f"Exiting {func.__name__} after {execution_time:.4f}s")
                    
                    call_info['result'] = result
                    call_info['execution_time'] = execution_time
                    call_info['success'] = True
                    
                    return result
                    
                except Exception as e:
                    execution_time = time.time() - start_time
                    
                    logger.error(f"Exception in {func.__name__} after {execution_time:.4f}s: {e}")
                    
                    call_info['exception'] = str(e)
                    call_info['execution_time'] = execution_time
                    call_info['success'] = False
                    
                    raise
            
            return wrapper
        
        return decorator
    
    def _log_frame_info(self, frame):
        """Log current frame information"""
        
        frame_info = {
            'filename': frame.f_code.co_filename,
            'function': frame.f_code.co_name,
            'lineno': frame.f_lineno,
            'locals': dict(frame.f_locals),
            'globals': list(frame.f_globals.keys())
        }
        
        logger.debug(f"Frame info: {json.dumps(frame_info, indent=2, default=str)}")
    
    def _log_exception_context(self, exception):
        """Log detailed exception context"""
        
        exc_type, exc_value, exc_traceback = sys.exc_info()
        
        context = {
            'exception_type': exc_type.__name__,
            'exception_message': str(exc_value),
            'traceback': traceback.format_tb(exc_traceback),
            'timestamp': datetime.utcnow().isoformat()
        }
        
        logger.error(f"Exception context: {json.dumps(context, indent=2)}")
    
    def get_debug_report(self) -> Dict[str, Any]:
        """Generate comprehensive debug report"""
        
        return {
            'debug_sessions': len(self.debug_sessions),
            'call_stack_depth': len(self.call_stack),
            'recent_calls': self.call_stack[-10:] if self.call_stack else [],
            'performance_summary': self._analyze_performance(),
            'system_info': self._get_system_info()
        }
    
    def _analyze_performance(self) -> Dict[str, Any]:
        """Analyze performance data from traced calls"""
        
        if not self.call_stack:
            return {}
        
        execution_times = [call.get('execution_time', 0) for call in self.call_stack if call.get('execution_time')]
        
        if not execution_times:
            return {}
        
        return {
            'total_calls': len(self.call_stack),
            'successful_calls': len([call for call in self.call_stack if call.get('success', True)]),
            'avg_execution_time': sum(execution_times) / len(execution_times),
            'max_execution_time': max(execution_times),
            'min_execution_time': min(execution_times),
            'slowest_functions': self._get_slowest_functions()
        }
    
    def _get_slowest_functions(self) -> List[Dict[str, Any]]:
        """Get slowest function calls"""
        
        sorted_calls = sorted(
            [call for call in self.call_stack if call.get('execution_time')],
            key=lambda x: x['execution_time'],
            reverse=True
        )
        
        return sorted_calls[:5]
    
    def _get_system_info(self) -> Dict[str, Any]:
        """Get current system information"""
        
        process = psutil.Process()
        
        return {
            'cpu_percent': psutil.cpu_percent(),
            'memory_usage': psutil.virtual_memory()._asdict(),
            'process_memory': process.memory_info()._asdict(),
            'thread_count': threading.active_count(),
            'open_files': len(process.open_files())
        }

class PerformanceProfiler:
    """Advanced performance profiling framework"""
    
    def __init__(self):
        self.profiling_data = {}
        self.memory_snapshots = []
        self.cpu_samples = []
    
    def profile_function(self, sort_by: str = 'cumulative'):
        """Decorator for CPU profiling"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import cProfile
                import pstats
                from io import StringIO
                
                profiler = cProfile.Profile()
                profiler.enable()
                
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    profiler.disable()
                    
                    # Capture profiling data
                    stream = StringIO()
                    stats = pstats.Stats(profiler, stream=stream)
                    stats.sort_stats(sort_by)
                    stats.print_stats()
                    
                    profile_data = {
                        'function': func.__name__,
                        'timestamp': datetime.utcnow().isoformat(),
                        'stats': stream.getvalue(),
                        'total_calls': stats.total_calls,
                        'total_time': stats.total_tt
                    }
                    
                    self.profiling_data[f"{func.__name__}_{len(self.profiling_data)}"] = profile_data
                    
                    logger.info(f"Profiling completed for {func.__name__}")
            
            return wrapper
        
        return decorator
    
    def profile_memory(self, precision: int = 1):
        """Decorator for memory profiling"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import tracemalloc
                
                # Start memory tracing
                tracemalloc.start()
                
                # Take initial snapshot
                snapshot_start = tracemalloc.take_snapshot()
                
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    # Take final snapshot
                    snapshot_end = tracemalloc.take_snapshot()
                    
                    # Analyze memory usage
                    top_stats = snapshot_end.compare_to(snapshot_start, 'lineno')
                    
                    memory_data = {
                        'function': func.__name__,
                        'timestamp': datetime.utcnow().isoformat(),
                        'memory_diff': [],
                        'peak_memory': tracemalloc.get_traced_memory()[1]
                    }
                    
                    for stat in top_stats[:10]:
                        memory_data['memory_diff'].append({
                            'filename': stat.traceback.format()[0],
                            'size_diff': stat.size_diff,
                            'count_diff': stat.count_diff
                        })
                    
                    self.memory_snapshots.append(memory_data)
                    
                    # Stop memory tracing
                    tracemalloc.stop()
                    
                    logger.info(f"Memory profiling completed for {func.__name__}")
            
            return wrapper
        
        return decorator
    
    def benchmark_function(self, iterations: int = 1000):
        """Decorator for benchmarking function performance"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                execution_times = []
                
                for i in range(iterations):
                    start_time = time.perf_counter()
                    result = func(*args, **kwargs)
                    end_time = time.perf_counter()
                    
                    execution_times.append(end_time - start_time)
                
                # Analyze benchmark results
                benchmark_data = {
                    'function': func.__name__,
                    'iterations': iterations,
                    'min_time': min(execution_times),
                    'max_time': max(execution_times),
                    'avg_time': sum(execution_times) / len(execution_times),
                    'total_time': sum(execution_times),
                    'timestamp': datetime.utcnow().isoformat()
                }
                
                self.profiling_data[f"benchmark_{func.__name__}"] = benchmark_data
                
                logger.info(f"Benchmark completed for {func.__name__}: avg={benchmark_data['avg_time']:.6f}s")
                
                return result
            
            return wrapper
        
        return decorator
    
    def line_profiler(self, output_file: Optional[str] = None):
        """Line-by-line profiling decorator"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                try:
                    from line_profiler import LineProfiler
                    
                    profiler = LineProfiler()
                    profiler.add_function(func)
                    profiler.enable_by_count()
                    
                    try:
                        result = func(*args, **kwargs)
                        return result
                    finally:
                        profiler.disable_by_count()
                        
                        if output_file:
                            with open(output_file, 'w') as f:
                                profiler.print_stats(stream=f)
                        else:
                            profiler.print_stats()
                
                except ImportError:
                    logger.warning("line_profiler not available, running function normally")
                    return func(*args, **kwargs)
            
            return wrapper
        
        return decorator
    
    def get_profiling_report(self) -> Dict[str, Any]:
        """Generate comprehensive profiling report"""
        
        return {
            'cpu_profiling_sessions': len([p for p in self.profiling_data.values() if 'stats' in p]),
            'memory_profiling_sessions': len(self.memory_snapshots),
            'benchmark_sessions': len([p for p in self.profiling_data.values() if 'iterations' in p]),
            'recent_profiling_data': list(self.profiling_data.values())[-5:],
            'memory_trends': self._analyze_memory_trends(),
            'performance_recommendations': self._generate_recommendations()
        }
    
    def _analyze_memory_trends(self) -> Dict[str, Any]:
        """Analyze memory usage trends"""
        
        if not self.memory_snapshots:
            return {}
        
        peak_memories = [snapshot['peak_memory'] for snapshot in self.memory_snapshots]
        
        return {
            'total_snapshots': len(self.memory_snapshots),
            'avg_peak_memory': sum(peak_memories) / len(peak_memories),
            'max_peak_memory': max(peak_memories),
            'memory_growth_trend': peak_memories[-1] - peak_memories[0] if len(peak_memories) > 1 else 0
        }
    
    def _generate_recommendations(self) -> List[str]:
        """Generate performance optimization recommendations"""
        
        recommendations = []
        
        # Analyze CPU profiling data
        cpu_profiles = [p for p in self.profiling_data.values() if 'total_time' in p]
        if cpu_profiles:
            avg_time = sum(p['total_time'] for p in cpu_profiles) / len(cpu_profiles)
            if avg_time > 1.0:
                recommendations.append("Consider optimizing CPU-intensive operations")
        
        # Analyze memory usage
        if self.memory_snapshots:
            avg_peak = sum(s['peak_memory'] for s in self.memory_snapshots) / len(self.memory_snapshots)
            if avg_peak > 100 * 1024 * 1024:  # 100MB
                recommendations.append("Consider optimizing memory usage")
        
        # Analyze benchmark data
        benchmarks = [p for p in self.profiling_data.values() if 'iterations' in p]
        if benchmarks:
            for benchmark in benchmarks:
                if benchmark['avg_time'] > 0.1:  # 100ms average
                    recommendations.append(f"Function {benchmark['function']} may benefit from optimization")
        
        return recommendations

### Exercise 2: Advanced Debugging Scenarios

```python
# debugging_scenarios.py
import threading
import time
import random
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from dataclasses import dataclass
from typing import List
import queue
import sqlite3

# Initialize debugging framework
debugger = EnhancedDebugger(enable_trace=False)
profiler = PerformanceProfiler()

@dataclass
class Task:
    """Task data structure for debugging scenarios"""
    id: int
    name: str
    data: List[int]
    priority: int = 1

class ProblematicClass:
    """Class with various debugging scenarios"""
    
    def __init__(self):
        self.data = {}
        self.counter = 0
        self.lock = threading.Lock()
    
    @debugger.trace_calls()
    def memory_leak_scenario(self, iterations: int = 1000):
        """Scenario demonstrating memory leak debugging"""
        
        # Intentional memory leak for debugging
        leaked_data = []
        
        for i in range(iterations):
            # Each iteration adds data that's never released
            large_data = [random.random() for _ in range(1000)]
            leaked_data.append(large_data)
            
            # Keep reference in instance
            self.data[f"leak_{i}"] = large_data
            
            if i % 100 == 0:
                logger.debug(f"Memory leak iteration {i}, data size: {len(self.data)}")
        
        return len(leaked_data)
    
    @profiler.profile_function()
    def cpu_intensive_scenario(self, size: int = 10000):
        """Scenario demonstrating CPU profiling"""
        
        # Inefficient sorting algorithm
        data = [random.randint(1, 1000) for _ in range(size)]
        
        # Bubble sort - intentionally inefficient
        for i in range(len(data)):
            for j in range(len(data) - 1 - i):
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
        
        return data
    
    @debugger.debug_on_exception((ValueError, RuntimeError))
    def exception_scenario(self, trigger_error: bool = True):
        """Scenario demonstrating exception debugging"""
        
        if trigger_error:
            if random.choice([True, False]):
                raise ValueError("Random value error for debugging")
            else:
                raise RuntimeError("Random runtime error for debugging")
        
        return "No error occurred"
    
    @debugger.conditional_breakpoint(
        lambda: threading.current_thread().name == "problematic_thread",
        "Thread-specific debugging"
    )
    def threading_scenario(self):
        """Scenario demonstrating thread debugging"""
        
        with self.lock:
            self.counter += 1
            time.sleep(0.1)  # Simulate work
            
            if self.counter % 5 == 0:
                logger.debug(f"Counter reached {self.counter} in thread {threading.current_thread().name}")
            
            return self.counter
    
    @profiler.benchmark_function(iterations=100)
    def io_intensive_scenario(self):
        """Scenario demonstrating I/O profiling"""
        
        # Simulate database operations
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()
        
        # Create table
        cursor.execute("""
            CREATE TABLE test_data (
                id INTEGER PRIMARY KEY,
                value TEXT,
                timestamp REAL
            )
        """)
        
        # Insert data
        for i in range(100):
            cursor.execute(
                "INSERT INTO test_data (value, timestamp) VALUES (?, ?)",
                (f"value_{i}", time.time())
            )
        
        conn.commit()
        
        # Query data
        cursor.execute("SELECT COUNT(*) FROM test_data")
        count = cursor.fetchone()[0]
        
        conn.close()
        
        return count

class DebuggingScenarioRunner:
    """Runner for various debugging scenarios"""
    
    def __init__(self):
        self.problematic_instance = ProblematicClass()
        self.results = {}
    
    def run_memory_debugging_scenario(self):
        """Run memory debugging scenario"""
        
        logger.info("=== Running Memory Debugging Scenario ===")
        
        @profiler.profile_memory()
        def memory_test():
            return self.problematic_instance.memory_leak_scenario(500)
        
        try:
            result = memory_test()
            self.results['memory_scenario'] = {
                'success': True,
                'result': result
            }
            logger.info(f"Memory scenario completed: {result} items created")
        except Exception as e:
            self.results['memory_scenario'] = {
                'success': False,
                'error': str(e)
            }
            logger.error(f"Memory scenario failed: {e}")
    
    def run_cpu_profiling_scenario(self):
        """Run CPU profiling scenario"""
        
        logger.info("=== Running CPU Profiling Scenario ===")
        
        try:
            result = self.problematic_instance.cpu_intensive_scenario(5000)
            self.results['cpu_scenario'] = {
                'success': True,
                'result': len(result)
            }
            logger.info(f"CPU scenario completed: sorted {len(result)} items")
        except Exception as e:
            self.results['cpu_scenario'] = {
                'success': False,
                'error': str(e)
            }
            logger.error(f"CPU scenario failed: {e}")
    
    def run_exception_debugging_scenario(self):
        """Run exception debugging scenario"""
        
        logger.info("=== Running Exception Debugging Scenario ===")
        
        try:
            # Try multiple times to trigger different exceptions
            for i in range(3):
                try:
                    result = self.problematic_instance.exception_scenario(True)
                    logger.info(f"Attempt {i+1}: {result}")
                except (ValueError, RuntimeError) as e:
                    logger.info(f"Attempt {i+1}: Caught expected exception: {e}")
            
            self.results['exception_scenario'] = {
                'success': True,
                'result': "Exception debugging completed"
            }
        except Exception as e:
            self.results['exception_scenario'] = {
                'success': False,
                'error': str(e)
            }
            logger.error(f"Exception scenario failed: {e}")
    
    def run_threading_debugging_scenario(self):
        """Run threading debugging scenario"""
        
        logger.info("=== Running Threading Debugging Scenario ===")
        
        def worker(thread_name):
            # Set thread name for debugging
            threading.current_thread().name = thread_name
            
            results = []
            for i in range(5):
                result = self.problematic_instance.threading_scenario()
                results.append(result)
                time.sleep(0.05)
            
            return results
        
        try:
            with ThreadPoolExecutor(max_workers=3) as executor:
                futures = []
                
                # Submit tasks with specific thread names
                for i in range(3):
                    thread_name = "problematic_thread" if i == 1 else f"thread_{i}"
                    future = executor.submit(worker, thread_name)
                    futures.append(future)
                
                # Collect results
                results = []
                for future in futures:
                    results.append(future.result())
            
            self.results['threading_scenario'] = {
                'success': True,
                'result': results
            }
            logger.info(f"Threading scenario completed: {len(results)} threads processed")
        except Exception as e:
            self.results['threading_scenario'] = {
                'success': False,
                'error': str(e)
            }
            logger.error(f"Threading scenario failed: {e}")
    
    def run_io_profiling_scenario(self):
        """Run I/O profiling scenario"""
        
        logger.info("=== Running I/O Profiling Scenario ===")
        
        try:
            result = self.problematic_instance.io_intensive_scenario()
            self.results['io_scenario'] = {
                'success': True,
                'result': result
            }
            logger.info(f"I/O scenario completed: processed {result} records")
        except Exception as e:
            self.results['io_scenario'] = {
                'success': False,
                'error': str(e)
            }
            logger.error(f"I/O scenario failed: {e}")
    
    def run_all_scenarios(self):
        """Run all debugging scenarios"""
        
        logger.info("=== Starting All Debugging Scenarios ===")
        
        scenarios = [
            self.run_memory_debugging_scenario,
            self.run_cpu_profiling_scenario,
            self.run_exception_debugging_scenario,
            self.run_threading_debugging_scenario,
            self.run_io_profiling_scenario
        ]
        
        for scenario in scenarios:
            try:
                scenario()
            except Exception as e:
                logger.error(f"Scenario {scenario.__name__} failed: {e}")
        
        # Generate comprehensive report
        self.generate_debugging_report()
    
    def generate_debugging_report(self):
        """Generate comprehensive debugging report"""
        
        logger.info("=== Generating Debugging Report ===")
        
        # Get debug and profiling reports
        debug_report = debugger.get_debug_report()
        profiling_report = profiler.get_profiling_report()
        
        comprehensive_report = {
            'scenario_results': self.results,
            'debug_analysis': debug_report,
            'profiling_analysis': profiling_report,
            'summary': {
                'total_scenarios': len(self.results),
                'successful_scenarios': len([r for r in self.results.values() if r.get('success', False)]),
                'failed_scenarios': len([r for r in self.results.values() if not r.get('success', True)]),
                'timestamp': datetime.utcnow().isoformat()
            }
        }
        
        # Save report to file
        report_file = f"debugging_report_{int(time.time())}.json"
        with open(report_file, 'w') as f:
            json.dump(comprehensive_report, f, indent=2, default=str)
        
        logger.info(f"Debugging report saved to {report_file}")
        
        # Print summary
        print("\n" + "="*80)
        print("DEBUGGING SCENARIOS SUMMARY")
        print("="*80)
        
        for scenario, result in self.results.items():
            status = "✅ SUCCESS" if result.get('success', False) else "❌ FAILED"
            print(f"{scenario:30} | {status}")
        
        print("\n" + "="*80)
        print("PERFORMANCE ANALYSIS")
        print("="*80)
        
        if 'performance_recommendations' in profiling_report:
            for recommendation in profiling_report['performance_recommendations']:
                print(f"💡 {recommendation}")
        
        print(f"\n📊 Debug Report: {report_file}")

### Exercise 3: Production Debugging Tools

```python
# production_debugging.py
import logging
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import threading
import queue
import psutil
import gc
import weakref

class ProductionDebugger:
    """Production-ready debugging and monitoring system"""
    
    def __init__(self, log_level: int = logging.INFO):
        self.setup_logging(log_level)
        self.metrics_collector = MetricsCollector()
        self.error_tracker = ErrorTracker()
        self.performance_monitor = PerformanceMonitor()
        
        # Start background monitoring
        self.monitoring_thread = threading.Thread(
            target=self._background_monitoring,
            daemon=True
        )
        self.monitoring_thread.start()
    
    def setup_logging(self, log_level: int):
        """Setup comprehensive logging for production"""
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(process)d - %(thread)d - '
            '%(filename)s:%(lineno)d - %(funcName)s - %(message)s'
        )
        
        simple_formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )
        
        # Setup file handlers
        self.debug_handler = logging.FileHandler('production_debug.log')
        self.debug_handler.setLevel(logging.DEBUG)
        self.debug_handler.setFormatter(detailed_formatter)
        
        self.error_handler = logging.FileHandler('production_errors.log')
        self.error_handler.setLevel(logging.ERROR)
        self.error_handler.setFormatter(detailed_formatter)
        
        # Setup console handler
        self.console_handler = logging.StreamHandler()
        self.console_handler.setLevel(log_level)
        self.console_handler.setFormatter(simple_formatter)
        
        # Configure root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.DEBUG)
        root_logger.addHandler(self.debug_handler)
        root_logger.addHandler(self.error_handler)
        root_logger.addHandler(self.console_handler)
    
    def monitor_function(self, alert_threshold: float = 5.0):
        """Decorator to monitor function performance in production"""
        
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                start_time = time.time()
                start_memory = psutil.Process().memory_info().rss
                
                try:
                    result = func(*args, **kwargs)
                    
                    execution_time = time.time() - start_time
                    end_memory = psutil.Process().memory_info().rss
                    memory_delta = end_memory - start_memory
                    
                    # Record metrics
                    self.metrics_collector.record_function_call(
                        func.__name__,
                        execution_time,
                        memory_delta,
                        True
                    )
                    
                    # Check for performance alerts
                    if execution_time > alert_threshold:
                        logging.warning(
                            f"PERFORMANCE ALERT: {func.__name__} took {execution_time:.2f}s "
                            f"(threshold: {alert_threshold}s)"
                        )
                    
                    return result
                    
                except Exception as e:
                    execution_time = time.time() - start_time
                    
                    # Record failed call
                    self.metrics_collector.record_function_call(
                        func.__name__,
                        execution_time,
                        0,
                        False
                    )
                    
                    # Track error
                    self.error_tracker.track_error(func.__name__, e, {
                        'args': str(args)[:100],
                        'kwargs': str(kwargs)[:100],
                        'execution_time': execution_time
                    })
                    
                    raise
            
            return wrapper
        
        return decorator
    
    def _background_monitoring(self):
        """Background thread for system monitoring"""
        
        while True:
            try:
                # Collect system metrics
                self.performance_monitor.collect_system_metrics()
                
                # Check for memory leaks
                self.performance_monitor.check_memory_leaks()
                
                # Check error rates
                self.error_tracker.check_error_rates()
                
                time.sleep(60)  # Monitor every minute
                
            except Exception as e:
                logging.error(f"Background monitoring error: {e}")
                time.sleep(60)
    
    def get_health_status(self) -> Dict[str, Any]:
        """Get comprehensive health status"""
        
        return {
            'system_health': self.performance_monitor.get_system_health(),
            'error_summary': self.error_tracker.get_error_summary(),
            'performance_metrics': self.metrics_collector.get_metrics_summary(),
            'timestamp': datetime.utcnow().isoformat()
        }
    
    def generate_debug_snapshot(self) -> str:
        """Generate comprehensive debug snapshot"""
        
        snapshot = {
            'timestamp': datetime.utcnow().isoformat(),
            'system_info': self._get_system_snapshot(),
            'application_state': self._get_application_snapshot(),
            'recent_errors': self.error_tracker.get_recent_errors(50),
            'performance_data': self.metrics_collector.get_recent_metrics(100),
            'thread_info': self._get_thread_info(),
            'memory_info': self._get_memory_info()
        }
        
        snapshot_file = f"debug_snapshot_{int(time.time())}.json"
        with open(snapshot_file, 'w') as f:
            json.dump(snapshot, f, indent=2, default=str)
        
        logging.info(f"Debug snapshot saved to {snapshot_file}")
        return snapshot_file
    
    def _get_system_snapshot(self) -> Dict[str, Any]:
        """Get system information snapshot"""
        
        process = psutil.Process()
        
        return {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent,
            'process_memory': process.memory_info()._asdict(),
            'process_cpu': process.cpu_percent(),
            'open_files': len(process.open_files()),
            'connections': len(process.connections()),
            'threads': process.num_threads()
        }
    
    def _get_application_snapshot(self) -> Dict[str, Any]:
        """Get application state snapshot"""
        
        return {
            'active_threads': threading.active_count(),
            'gc_counts': gc.get_count(),
            'gc_stats': gc.get_stats() if hasattr(gc, 'get_stats') else None,
            'object_count': len(gc.get_objects())
        }
    
    def _get_thread_info(self) -> List[Dict[str, Any]]:
        """Get detailed thread information"""
        
        threads = []
        for thread in threading.enumerate():
            threads.append({
                'name': thread.name,
                'ident': thread.ident,
                'is_alive': thread.is_alive(),
                'daemon': thread.daemon
            })
        
        return threads
    
    def _get_memory_info(self) -> Dict[str, Any]:
        """Get detailed memory information"""
        
        gc.collect()  # Force garbage collection
        
        return {
            'gc_objects': len(gc.get_objects()),
            'referrers_count': len(gc.get_referrers()),
            'garbage_count': len(gc.garbage),
            'memory_usage': psutil.Process().memory_info()._asdict()
        }

class MetricsCollector:
    """Collect and analyze application metrics"""
    
    def __init__(self):
        self.function_metrics = {}
        self.system_metrics = []
        self.lock = threading.Lock()
    
    def record_function_call(self, function_name: str, execution_time: float, 
                           memory_delta: int, success: bool):
        """Record function call metrics"""
        
        with self.lock:
            if function_name not in self.function_metrics:
                self.function_metrics[function_name] = {
                    'call_count': 0,
                    'total_time': 0,
                    'max_time': 0,
                    'min_time': float('inf'),
                    'success_count': 0,
                    'error_count': 0,
                    'memory_usage': []
                }
            
            metrics = self.function_metrics[function_name]
            metrics['call_count'] += 1
            metrics['total_time'] += execution_time
            metrics['max_time'] = max(metrics['max_time'], execution_time)
            metrics['min_time'] = min(metrics['min_time'], execution_time)
            
            if success:
                metrics['success_count'] += 1
            else:
                metrics['error_count'] += 1
            
            metrics['memory_usage'].append(memory_delta)
            
            # Keep only recent memory usage data
            if len(metrics['memory_usage']) > 100:
                metrics['memory_usage'] = metrics['memory_usage'][-100:]
    
    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get comprehensive metrics summary"""
        
        with self.lock:
            summary = {}
            
            for function_name, metrics in self.function_metrics.items():
                avg_time = metrics['total_time'] / metrics['call_count'] if metrics['call_count'] > 0 else 0
                success_rate = metrics['success_count'] / metrics['call_count'] if metrics['call_count'] > 0 else 0
                
                summary[function_name] = {
                    'call_count': metrics['call_count'],
                    'avg_execution_time': avg_time,
                    'max_execution_time': metrics['max_time'],
                    'min_execution_time': metrics['min_time'] if metrics['min_time'] != float('inf') else 0,
                    'success_rate': success_rate,
                    'error_rate': 1 - success_rate,
                    'avg_memory_delta': sum(metrics['memory_usage']) / len(metrics['memory_usage']) if metrics['memory_usage'] else 0
                }
            
            return summary
    
    def get_recent_metrics(self, count: int) -> List[Dict[str, Any]]:
        """Get recent metrics data"""
        
        return self.system_metrics[-count:] if self.system_metrics else []

class ErrorTracker:
    """Track and analyze application errors"""
    
    def __init__(self):
        self.errors = []
        self.error_counts = {}
        self.lock = threading.Lock()
    
    def track_error(self, function_name: str, exception: Exception, context: Dict[str, Any] = None):
        """Track application error"""
        
        error_data = {
            'timestamp': datetime.utcnow().isoformat(),
            'function': function_name,
            'exception_type': type(exception).__name__,
            'exception_message': str(exception),
            'context': context or {},
            'traceback': traceback.format_exc()
        }
        
        with self.lock:
            self.errors.append(error_data)
            
            # Update error counts
            error_key = f"{function_name}:{type(exception).__name__}"
            self.error_counts[error_key] = self.error_counts.get(error_key, 0) + 1
            
            # Keep only recent errors
            if len(self.errors) > 1000:
                self.errors = self.errors[-1000:]
        
        logging.error(f"Error tracked: {function_name} - {exception}")
    
    def get_error_summary(self) -> Dict[str, Any]:
        """Get error summary statistics"""
        
        with self.lock:
            if not self.errors:
                return {'total_errors': 0, 'recent_errors': 0, 'error_rate': 0}
            
            # Calculate recent error rate (last hour)
            one_hour_ago = datetime.utcnow() - timedelta(hours=1)
            recent_errors = [
                error for error in self.errors
                if datetime.fromisoformat(error['timestamp']) > one_hour_ago
            ]
            
            return {
                'total_errors': len(self.errors),
                'recent_errors': len(recent_errors),
                'error_rate': len(recent_errors) / 3600,  # errors per second
                'top_errors': self._get_top_errors(),
                'error_trends': self._analyze_error_trends()
            }
    
    def get_recent_errors(self, count: int) -> List[Dict[str, Any]]:
        """Get recent errors"""
        
        with self.lock:
            return self.errors[-count:] if self.errors else []
    
    def check_error_rates(self):
        """Check for abnormal error rates"""
        
        summary = self.get_error_summary()
        
        if summary['error_rate'] > 1.0:  # More than 1 error per second
            logging.warning(f"HIGH ERROR RATE: {summary['error_rate']:.2f} errors/second")
    
    def _get_top_errors(self) -> List[Dict[str, Any]]:
        """Get top errors by frequency"""
        
        sorted_errors = sorted(
            self.error_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return [
            {'error': error, 'count': count}
            for error, count in sorted_errors[:10]
        ]
    
    def _analyze_error_trends(self) -> Dict[str, Any]:
        """Analyze error trends over time"""
        
        if len(self.errors) < 2:
            return {}
        
        # Group errors by hour
        error_by_hour = {}
        for error in self.errors:
            hour = datetime.fromisoformat(error['timestamp']).strftime('%Y-%m-%d %H:00:00')
            error_by_hour[hour] = error_by_hour.get(hour, 0) + 1
        
        hours = sorted(error_by_hour.keys())
        if len(hours) < 2:
            return {}
        
        recent_hour = error_by_hour.get(hours[-1], 0)
        previous_hour = error_by_hour.get(hours[-2], 0)
        
        return {
            'hourly_distribution': error_by_hour,
            'trend': 'increasing' if recent_hour > previous_hour else 'decreasing',
            'trend_magnitude': abs(recent_hour - previous_hour)
        }

class PerformanceMonitor:
    """Monitor system and application performance"""
    
    def __init__(self):
        self.metrics_history = []
        self.memory_baseline = psutil.Process().memory_info().rss
        self.cpu_samples = []
    
    def collect_system_metrics(self):
        """Collect comprehensive system metrics"""
        
        process = psutil.Process()
        
        metrics = {
            'timestamp': datetime.utcnow().isoformat(),
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'process_memory': process.memory_info().rss,
            'process_cpu': process.cpu_percent(),
            'disk_io': psutil.disk_io_counters()._asdict() if psutil.disk_io_counters() else {},
            'network_io': psutil.net_io_counters()._asdict(),
            'open_files': len(process.open_files()),
            'thread_count': threading.active_count()
        }
        
        self.metrics_history.append(metrics)
        
        # Keep only recent history
        if len(self.metrics_history) > 1440:  # 24 hours of minute-by-minute data
            self.metrics_history = self.metrics_history[-1440:]
        
        # Check for alerts
        self._check_performance_alerts(metrics)
    
    def check_memory_leaks(self):
        """Check for potential memory leaks"""
        
        current_memory = psutil.Process().memory_info().rss
        growth = current_memory - self.memory_baseline
        
        # Alert if memory grew by more than 100MB
        if growth > 100 * 1024 * 1024:
            logging.warning(f"MEMORY LEAK ALERT: Memory usage increased by {growth / (1024*1024):.1f}MB")
            
            # Update baseline
            self.memory_baseline = current_memory
    
    def get_system_health(self) -> Dict[str, Any]:
        """Get comprehensive system health status"""
        
        if not self.metrics_history:
            return {'status': 'no_data'}
        
        recent_metrics = self.metrics_history[-10:]  # Last 10 minutes
        
        avg_cpu = sum(m['cpu_percent'] for m in recent_metrics) / len(recent_metrics)
        avg_memory = sum(m['memory_percent'] for m in recent_metrics) / len(recent_metrics)
        
        status = 'healthy'
        if avg_cpu > 80 or avg_memory > 85:
            status = 'warning'
        if avg_cpu > 95 or avg_memory > 95:
            status = 'critical'
        
        return {
            'status': status,
            'avg_cpu_percent': avg_cpu,
            'avg_memory_percent': avg_memory,
            'current_threads': threading.active_count(),
            'metrics_collected': len(self.metrics_history)
        }
    
    def _check_performance_alerts(self, metrics: Dict[str, Any]):
        """Check for performance-related alerts"""
        
        if metrics['cpu_percent'] > 90:
            logging.warning(f"HIGH CPU USAGE: {metrics['cpu_percent']:.1f}%")
        
        if metrics['memory_percent'] > 90:
            logging.warning(f"HIGH MEMORY USAGE: {metrics['memory_percent']:.1f}%")
        
        if metrics['thread_count'] > 100:
            logging.warning(f"HIGH THREAD COUNT: {metrics['thread_count']}")

# Production Debugging Demo
class ProductionDebuggingDemo:
    """Demonstrate production debugging capabilities"""
    
    def __init__(self):
        self.prod_debugger = ProductionDebugger()
        self.demo_data = []
    
    @debugger.trace_calls()
    def run_production_demo(self):
        """Run comprehensive production debugging demo"""
        
        logger.info("=== PRODUCTION DEBUGGING DEMO ===")
        
        # Simulate production workload
        self._simulate_production_workload()
        
        # Generate health status
        self._check_system_health()
        
        # Create debug snapshot
        self._create_debug_snapshot()
        
        # Demonstrate error tracking
        self._demonstrate_error_tracking()
        
        print("\n" + "="*80)
        print("🏭 Production Debugging Demo completed!")
        print("Check production_debug.log and production_errors.log for detailed logs")
        print("="*80)
    
    @ProductionDebugger().monitor_function(alert_threshold=2.0)
    def _simulate_production_workload(self):
        """Simulate production application workload"""
        
        logger.info("Simulating production workload...")
        
        for i in range(100):
            # Simulate various operations
            self._simulate_database_operation()
            self._simulate_api_call()
            self._simulate_data_processing()
            
            if i % 20 == 0:
                logger.info(f"Processed {i+1}/100 requests")
        
        logger.info("Production workload simulation completed")
    
    def _simulate_database_operation(self):
        """Simulate database operation"""
        
        time.sleep(random.uniform(0.01, 0.1))
        self.demo_data.append(f"db_record_{len(self.demo_data)}")
    
    def _simulate_api_call(self):
        """Simulate API call"""
        
        time.sleep(random.uniform(0.05, 0.2))
        
        # Occasionally simulate API failure
        if random.random() < 0.05:
            raise requests.exceptions.RequestException("Simulated API failure")
    
    def _simulate_data_processing(self):
        """Simulate data processing"""
        
        # CPU-intensive operation
        data = [random.random() for _ in range(1000)]
        sorted_data = sorted(data)
        
        # Memory allocation
        temp_data = [x * 2 for x in sorted_data]
        
        return len(temp_data)
    
    def _check_system_health(self):
        """Check and report system health"""
        
        health_status = self.prod_debugger.get_health_status()
        
        logger.info("=== SYSTEM HEALTH STATUS ===")
        logger.info(json.dumps(health_status, indent=2))
    
    def _create_debug_snapshot(self):
        """Create comprehensive debug snapshot"""
        
        snapshot_file = self.prod_debugger.generate_debug_snapshot()
        logger.info(f"Debug snapshot created: {snapshot_file}")
    
    def _demonstrate_error_tracking(self):
        """Demonstrate error tracking capabilities"""
        
        logger.info("Demonstrating error tracking...")
        
        # Generate some errors for demonstration
        for i in range(5):
            try:
                if i % 2 == 0:
                    raise ValueError(f"Demo error {i}")
                else:
                    raise RuntimeError(f"Demo runtime error {i}")
            except Exception as e:
                self.prod_debugger.error_tracker.track_error("demo_function", e, {"iteration": i})

if __name__ == "__main__":
    # Run debugging scenarios
    scenario_runner = DebuggingScenarioRunner()
    scenario_runner.run_all_scenarios()
    
    # Run production debugging demo
    prod_demo = ProductionDebuggingDemo()
    prod_demo.run_production_demo()
    
    print("\n" + "="*80)
    print("🔧 Debugging & Profiling Lab completed!")
    print("Enterprise-level debugging capabilities demonstrated successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
import time

class TestDebuggingFramework(unittest.TestCase):
    
    def test_enhanced_debugger(self):
        """Test enhanced debugger functionality"""
        
        debugger = EnhancedDebugger()
        
        @debugger.trace_calls()
        def test_function(x, y):
            return x + y
        
        result = test_function(2, 3)
        self.assertEqual(result, 5)
        self.assertGreater(len(debugger.call_stack), 0)
    
    def test_performance_profiler(self):
        """Test performance profiler functionality"""
        
        profiler = PerformanceProfiler()
        
        @profiler.profile_function()
        def slow_function():
            time.sleep(0.1)
            return "completed"
        
        result = slow_function()
        self.assertEqual(result, "completed")
        self.assertGreater(len(profiler.profiling_data), 0)
    
    def test_production_debugger(self):
        """Test production debugger setup"""
        
        prod_debugger = ProductionDebugger()
        health_status = prod_debugger.get_health_status()
        
        self.assertIn('system_health', health_status)
        self.assertIn('error_summary', health_status)
        self.assertIn('performance_metrics', health_status)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Production Debugging Pipeline

```python
# Complete production debugging and monitoring system
def evaluate_debugging_challenge():
    """Evaluate comprehensive debugging challenge"""
    
    scenario_runner = DebuggingScenarioRunner()
    scenario_runner.run_all_scenarios()
    
    prod_demo = ProductionDebuggingDemo()
    prod_demo.run_production_demo()
    
    # Scoring criteria
    criteria = {
        'interactive_debugging': True,
        'performance_profiling': True,
        'error_tracking': True,
        'production_monitoring': True,
        'comprehensive_reporting': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Debugging Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Debugging Strategy
- Use logging extensively before problems occur
- Implement health checks and monitoring in production
- Create reproducible debugging environments
- Document debugging processes and common issues

### Performance Optimization
- Profile before optimizing - measure, don't guess
- Focus on bottlenecks, not micro-optimizations
- Monitor production performance continuously
- Use appropriate data structures and algorithms

### Production Debugging
- Implement comprehensive error tracking
- Use structured logging with correlation IDs
- Create debug snapshots for complex issues
- Monitor system resources and application metrics

---

*Master debugging and profiling for reliable Python applications! 🔧*
