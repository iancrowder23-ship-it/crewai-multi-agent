def print_phase_info():
    """Print Phase 0 information"""
    print_header("MILSIM SYSTEM - PHASE 0: FOUNDATION")
    print(f"Project: {Config.PROJECT_NAME}")
    print(f"Target Scale: {Config.TARGET_SCALE}")
    print(f"VPS Specs: {Config.VPS_SPECS['ram']} RAM, {Config.VPS_SPECS['cpu']}, {Config.VPS_SPECS['storage']}")
    print(f"\nPhase 0 Goal: Architecture & Technical Planning")
    print("This phase will produce:")
    print("  1. Technical Analysis (WebSocket vs Webhook, Resource Allocation)")
    print("  2. System Architecture (Service Design, Data Flow)")
    print("  3. Database Schema (SQL + ERD)")
    print("  4. API Specification (OpenAPI)")
    print("  5. Security Plan (Auth, Permissions, Threats)")
    print("  6. Deployment Guide (Complete VPS setup instructions)")  # NEW
    print(f"\nOutputs will be saved to: {Config.PHASE0_OUTPUT}")