{% extends "base.html" %}

{% block content %}
<div class="container admin-container">
    <div class="admin-header">
        <h2 class="page-title">Admin Dashboard</h2>
        <a href="/api/admin/export/orders" class="btn btn-primary">Export to Excel</a>
    </div>

    <!-- Table is usually hydrated via fetch, or just using export for simplicity. Let's add a basic structure -->
    <div class="table-responsive">
        <table class="admin-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Customer</th>
                    <th>Email</th>
                    <th>Total</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody id="admin-orders-body">
                <tr><td colspan="5">Export to view full details.</td></tr>
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
