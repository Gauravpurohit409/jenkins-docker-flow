#!/usr/bin/env python3
"""
Curious Layer Workflow Execution Engine
Simple execution engine that processes workflow.json and mcp_servers.json
"""

import json
import sys
from datetime import datetime


def load_json_file(file_path):
    """Load and parse JSON file"""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found - {file_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {file_path} - {e}")
        sys.exit(1)


def print_workflow_info(workflow):
    """Print workflow information"""
    print("\n" + "="*60)
    print("  WORKFLOW INFORMATION")
    print("="*60)
    print(f"Name: {workflow.get('name', 'Unknown')}")
    print(f"Description: {workflow.get('description', 'N/A')}")
    print(f"Author: {workflow.get('author', 'Unknown')}")
    print(f"Version: {workflow.get('metadata', {}).get('version', '1.0.0')}")
    print(f"Status: {workflow.get('metadata', {}).get('status', 'unknown')}")
    print(f"Actions: {len(workflow.get('actions', []))}")
    print(f"Triggers: {len(workflow.get('triggers', []))}")


def print_mcp_servers(mcp_data):
    """Print MCP server information"""
    print("\n" + "="*60)
    print("  MCP SERVERS")
    print("="*60)
    
    org = mcp_data.get('organization', {})
    print(f"Organization: {org.get('name', 'Unknown')}")
    print(f"Organization ID: {org.get('orgId', 'Unknown')}")
    
    servers = mcp_data.get('mcp_servers', [])
    print(f"\nTotal Servers: {len(servers)}")
    
    for idx, server in enumerate(servers, 1):
        print(f"\n  [{idx}] {server.get('name', 'Unknown')}")
        print(f"      URL: {server.get('url', 'N/A')}")
        print(f"      Protocol: {server.get('protocol', 'N/A')}")
        print(f"      Status: {server.get('status', 'unknown')}")
        print(f"      Technology: {server.get('local', {}).get('technology', 'N/A')}")


def execute_workflow(workflow, mcp_servers):
    """Execute the workflow (placeholder for actual execution logic)"""
    print("\n" + "="*60)
    print("  EXECUTING WORKFLOW")
    print("="*60)
    
    actions = workflow.get('actions', [])
    
    for action in actions:
        index = action.get('index', 0)
        tool_name = action.get('tool_name', 'Unknown')
        mcp_server_id = action.get('mcp_server_id', 'Unknown')
        
        print(f"\n[Action {index}] Executing: {tool_name}")
        print(f"  MCP Server ID: {mcp_server_id}")
        print(f"  Status: ✓ Simulated execution")
    
    print("\n" + "="*60)
    print("  ✓ WORKFLOW EXECUTION COMPLETED")
    print("="*60)


def main():
    """Main execution function"""
    print("="*60)
    print("  Curious Layer Workflow Execution Engine")
    print("  Started at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*60)
    
    # Load configuration files
    print("\nLoading configuration files...")
    workflow = load_json_file('/app/workflow.json')
    mcp_servers = load_json_file('/app/mcp_servers.json')
    print("✓ Configuration files loaded successfully")
    
    # Print information
    print_workflow_info(workflow)
    print_mcp_servers(mcp_servers)
    
    # Execute workflow
    execute_workflow(workflow, mcp_servers)
    
    # Hello message (as requested)
    print("\n" + "="*60)
    print("  Hello from Curious Layer Execution Engine! 👋")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
