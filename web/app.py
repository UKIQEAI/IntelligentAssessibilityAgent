"""Web interface for Intelligent Accessibility Assistant."""

from flask import Flask, render_template, request, jsonify, send_file
from pathlib import Path
import asyncio
from datetime import datetime
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from iaa.core.engine import AccessibilityEngine
from iaa.modules.web import WebAccessibilityModule
from iaa.modules.ai.enhancer import AIEnhancer
from iaa.reporters.html_reporter import HTMLReporter
from iaa.reporters.json_reporter import JSONReporter

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Store recent scans in memory (use database in production)
recent_scans = []


@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html', recent_scans=recent_scans[:10])


@app.route('/scan', methods=['POST'])
def scan():
    """Run accessibility scan."""
    data = request.json
    target = data.get('target')
    ai_enabled = data.get('ai_enabled', True)
    ai_mode = data.get('ai_mode', 'offline')
    
    if not target:
        return jsonify({'error': 'Target URL is required'}), 400
    
    try:
        # Run scan
        web_module = WebAccessibilityModule(config={"headless": True})
        engine = AccessibilityEngine(modules=[web_module])
        result = asyncio.run(engine.execute(target))
        
        # AI enhancement
        if ai_enabled:
            enhancer = AIEnhancer(offline=(ai_mode == 'offline'), enabled=True)
            result.issues = asyncio.run(enhancer.enhance_issues(result.issues))
        
        # Generate report
        report_path = Path(f"web/static/reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html")
        report_path.parent.mkdir(exist_ok=True)
        reporter = HTMLReporter()
        reporter.generate(result, report_path)
        
        # Store scan info
        scan_info = {
            'id': len(recent_scans) + 1,
            'target': target,
            'timestamp': result.timestamp.isoformat(),
            'total_issues': result.total_issues,
            'critical': result.critical_count,
            'serious': result.serious_count,
            'moderate': result.moderate_count,
            'minor': result.minor_count,
            'duration': result.duration_seconds,
            'report_url': f'/static/reports/{report_path.name}'
        }
        recent_scans.insert(0, scan_info)
        
        return jsonify(scan_info)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/stats')
def stats():
    """Get dashboard statistics."""
    total_scans = len(recent_scans)
    total_issues = sum(s['total_issues'] for s in recent_scans)
    avg_issues = total_issues / total_scans if total_scans > 0 else 0
    
    return jsonify({
        'total_scans': total_scans,
        'total_issues': total_issues,
        'avg_issues': round(avg_issues, 1),
        'critical_issues': sum(s['critical'] for s in recent_scans)
    })


@app.route('/health')
def health():
    """Health check endpoint for load balancer."""
    return jsonify({'status': 'healthy', 'service': 'IAA'})


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8000))
    app.run(debug=False, host='0.0.0.0', port=port)
