"""
Tests for reports API endpoints.
"""
import pytest


class TestQuarterlyReportsEndpoints:
    """Test suite for /api/reports/quarterly."""

    def test_get_all_quarterly_reports(self, client):
        """Test getting quarterly reports without filters."""
        response = client.get("/api/reports/quarterly")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        first = data[0]
        for field in ["quarter", "total_orders", "total_revenue",
                      "delivered_orders", "avg_order_value", "fulfillment_rate"]:
            assert field in first

    def test_quarterly_reports_sorted_and_valid_labels(self, client):
        """Test that quarters are sorted and use the Qn-YYYY format."""
        data = client.get("/api/reports/quarterly").json()
        quarters = [q["quarter"] for q in data]

        assert quarters == sorted(quarters)
        for quarter in quarters:
            assert quarter in ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025"]

    def test_quarterly_reports_calculation(self, client):
        """Test that quarterly totals match the raw orders."""
        all_orders = client.get("/api/orders").json()
        data = client.get("/api/reports/quarterly").json()

        # Every 2025 order belongs to exactly one quarter
        orders_2025 = [o for o in all_orders if o["order_date"].startswith("2025-")]
        assert sum(q["total_orders"] for q in data) == len(orders_2025)
        assert abs(sum(q["total_revenue"] for q in data)
                   - sum(o["total_value"] for o in orders_2025)) < 0.01

        for q in data:
            assert q["delivered_orders"] <= q["total_orders"]
            assert abs(q["avg_order_value"] - q["total_revenue"] / q["total_orders"]) < 0.01
            assert 0 <= q["fulfillment_rate"] <= 100

    def test_get_quarterly_reports_by_warehouse(self, client):
        """Test that the warehouse filter matches /api/orders with the same filter."""
        orders = client.get("/api/orders?warehouse=Tokyo").json()
        data = client.get("/api/reports/quarterly?warehouse=Tokyo").json()

        assert sum(q["total_orders"] for q in data) == len(orders)

    def test_get_quarterly_reports_by_quarter(self, client):
        """Test that a quarter filter returns only that quarter."""
        data = client.get("/api/reports/quarterly?month=Q2-2025").json()

        assert len(data) > 0
        assert all(q["quarter"] == "Q2-2025" for q in data)

    def test_get_quarterly_reports_multiple_filters(self, client):
        """Test combined filters match /api/orders with the same filters."""
        query = "warehouse=San Francisco&category=Sensors&status=Delivered"
        orders = client.get(f"/api/orders?{query}").json()
        data = client.get(f"/api/reports/quarterly?{query}").json()

        assert sum(q["total_orders"] for q in data) == len(orders)
        # Only delivered orders were included, so fulfillment is 100%
        for q in data:
            assert q["delivered_orders"] == q["total_orders"]
            assert q["fulfillment_rate"] == 100

    def test_get_quarterly_reports_no_matches(self, client):
        """Test that filters matching nothing return an empty list."""
        response = client.get("/api/reports/quarterly?warehouse=Nowhere")
        assert response.status_code == 200
        assert response.json() == []


class TestMonthlyTrendsEndpoints:
    """Test suite for /api/reports/monthly-trends."""

    def test_get_all_monthly_trends(self, client):
        """Test getting monthly trends without filters."""
        response = client.get("/api/reports/monthly-trends")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

        first = data[0]
        for field in ["month", "order_count", "revenue", "delivered_count"]:
            assert field in first

    def test_monthly_trends_sorted_format(self, client):
        """Test months are YYYY-MM strings in ascending order."""
        data = client.get("/api/reports/monthly-trends").json()
        months = [m["month"] for m in data]

        assert months == sorted(months)
        for month in months:
            assert len(month) == 7 and month[4] == "-"

    def test_monthly_trends_calculation(self, client):
        """Test monthly totals match the raw orders."""
        all_orders = client.get("/api/orders").json()
        data = client.get("/api/reports/monthly-trends").json()

        assert sum(m["order_count"] for m in data) == len(all_orders)
        assert abs(sum(m["revenue"] for m in data)
                   - sum(o["total_value"] for o in all_orders)) < 0.01
        for m in data:
            assert m["delivered_count"] <= m["order_count"]

    def test_get_monthly_trends_by_category(self, client):
        """Test that the category filter matches /api/orders with the same filter."""
        orders = client.get("/api/orders?category=Sensors").json()
        data = client.get("/api/reports/monthly-trends?category=Sensors").json()

        assert sum(m["order_count"] for m in data) == len(orders)

    def test_get_monthly_trends_by_month(self, client):
        """Test that a single-month filter returns only that month."""
        data = client.get("/api/reports/monthly-trends?month=2025-03").json()

        assert len(data) == 1
        assert data[0]["month"] == "2025-03"

    def test_get_monthly_trends_by_quarter(self, client):
        """Test that a quarter filter returns only that quarter's months."""
        data = client.get("/api/reports/monthly-trends?month=Q1-2025").json()

        assert len(data) > 0
        for m in data:
            assert m["month"] in ["2025-01", "2025-02", "2025-03"]

    def test_get_monthly_trends_by_status(self, client):
        """Test that the status filter keeps only matching orders."""
        data = client.get("/api/reports/monthly-trends?status=Delivered").json()

        for m in data:
            assert m["delivered_count"] == m["order_count"]
