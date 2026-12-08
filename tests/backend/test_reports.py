"""Tests for report endpoints and their filters."""
import pytest

ENDPOINTS = ["/api/reports/quarterly", "/api/reports/monthly-trends"]


class TestReports:
    def test_quarterly_unfiltered(self, client):
        data = client.get("/api/reports/quarterly").json()
        assert len(data) > 0
        for q in data:
            assert set(q) == {"quarter", "total_orders", "total_revenue", "delivered_orders",
                              "avg_order_value", "fulfillment_rate"}
            assert 0 <= q["fulfillment_rate"] <= 100
        keys = [(q["quarter"][3:], q["quarter"][:2]) for q in data]
        assert keys == sorted(keys)

    def test_monthly_unfiltered(self, client):
        data = client.get("/api/reports/monthly-trends").json()
        assert len(data) > 0
        assert set(data[0]) == {"month", "order_count", "revenue", "delivered_count"}
        months = [m["month"] for m in data]
        assert months == sorted(months)

    @pytest.mark.parametrize("url", ENDPOINTS)
    def test_all_equals_unfiltered(self, client, url):
        assert client.get(url, params={"warehouse": "all", "category": "all",
                                       "status": "all", "month": "all"}).json() == client.get(url).json()

    def test_filters_match_orders(self, client):
        orders = client.get("/api/orders").json()
        wh = orders[0]["warehouse"]
        expected = client.get("/api/orders", params={"warehouse": wh, "status": "Delivered"}).json()
        q = client.get("/api/reports/quarterly", params={"warehouse": wh, "status": "Delivered"}).json()
        m = client.get("/api/reports/monthly-trends", params={"warehouse": wh, "status": "Delivered"}).json()
        assert sum(x["total_orders"] for x in q) == len(expected)
        assert sum(x["order_count"] for x in m) == len(expected)
        assert all(x["fulfillment_rate"] == 100 for x in q)
        assert sum(x["order_count"] for x in m) < len(orders)

    def test_month_filter(self, client):
        month = client.get("/api/orders").json()[0]["order_date"][:7]
        m = client.get("/api/reports/monthly-trends", params={"month": month}).json()
        assert [x["month"] for x in m] == [month]

    @pytest.mark.parametrize("url", ENDPOINTS)
    def test_empty_result(self, client, url):
        response = client.get(url, params={"warehouse": "NoSuchWarehouse"})
        assert response.status_code == 200
        assert response.json() == []
