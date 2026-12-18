from flask import Flask, jsonify, request, send_from_directory

from web.leads import filter_leads, load_leads
from web.live_run import get_run_status, start_run
from web.paths import STATIC_DIR


def register_routes(app: Flask) -> None:
    @app.get("/api/leads")
    def api_leads():
        leads = load_leads()
        leads = filter_leads(
            leads,
            request.args.get("q", "").strip().lower(),
            request.args.get("min_subs", type=int),
            request.args.get("max_subs", type=int),
        )
        leads.sort(key=lambda lead: lead["subs"], reverse=True)
        return jsonify(leads)

    @app.get("/api/meta")
    def api_meta():
        leads = load_leads()
        subs = [lead["subs"] for lead in leads]
        return jsonify(
            {
                "total": len(leads),
                "min_subs": min(subs) if subs else 0,
                "max_subs": max(subs) if subs else 0,
            }
        )

    @app.post("/api/run")
    def api_start_run():
        body = request.get_json(force=True, silent=True) or {}
        query = (body.get("query") or "").strip()
        if not query:
            return jsonify({"error": "query is required"}), 400

        run_id = start_run(query)
        return jsonify({"run_id": run_id}), 202

    @app.get("/api/run/<run_id>")
    def api_run_status(run_id: str):
        status = get_run_status(run_id)
        if status is None:
            return jsonify({"error": "unknown run_id"}), 404
        return jsonify(status)

    @app.get("/")
    def index():
        return send_from_directory(STATIC_DIR, "index.html")
