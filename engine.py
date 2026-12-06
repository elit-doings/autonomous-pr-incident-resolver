import re
from collections import Counter
from datetime import datetime

def analyze_all_incidents(records):

    intelligence_results = []

    for record in records:

        incident = record["incident"]

        severity = (
            record.get("severity")
            or record.get("inferred_severity")
            or infer_incident_severity(incident)
        )

        classification = classify_incident(incident)
        priority = calculate_incident_priority(severity)

        root_cause = correlate_root_cause(
            classification["category"]
        )

        recommendation = generate_intelligent_recommendation(
            incident,
            severity
        )

        intelligence_results.append({
            "incident": incident,
            "category": classification["category"],
            "severity": severity,
            "priority_score": priority["priority_score"],
            "priority_level": priority["priority_level"],
            "possible_root_causes": root_cause["possible_root_causes"],
            "recommended_action": recommendation["recommended_action"],
            "human_approval_required": True,
            "automatic_execution": False,
            "execution_mode": "SIMULATION_ONLY"
        })

    return intelligence_results


def analyze_incident_trends(incidents):

    category_counts = Counter()

    for incident in incidents:

        category = identify_incident_category(incident)

        category_counts[category] += 1

    trend_results = []

    for category, count in category_counts.items():

        if count >= 5:
            trend = "HIGH_FREQUENCY"

        elif count >= 3:
            trend = "MODERATE_FREQUENCY"

        elif count >= 2:
            trend = "REPEATED_OCCURRENCE"

        else:
            trend = "SINGLE_OCCURRENCE"

        trend_results.append({
            "incident_category": category,
            "occurrence_count": count,
            "trend": trend
        })

    return trend_results


def analyze_service_dependencies(hypotheses):

    dependency_results = []

    for item in hypotheses:

        log = item["incident_log"].lower()

        if "database" in log:
            service = "DATABASE_SERVICE"

        elif "payment" in log:
            service = "PAYMENT_GATEWAY"

        elif "order" in log:
            service = "ORDER_PROCESSING_SERVICE"

        elif "notification" in log:
            service = "NOTIFICATION_SERVICE"

        else:
            continue

        dependencies = STAGE35_SERVICE_DEPENDENCIES.get(
            service, []
        )

        dependency_results.append({
            "affected_service": service,
            "possible_dependencies": dependencies,
            "severity": item["severity"],
            "dependency_status": "HYPOTHETICAL_MAPPING"
        })

    return dependency_results


def assess_business_impact(category):

    impact_rules = {
        "DATABASE_FAILURE": {
            "impact_score": 100,
            "business_impact": "VERY HIGH",
            "affected_operations": [
                "Database access",
                "Customer transactions",
                "Application services"
            ]
        },

        "PAYMENT_FAILURE": {
            "impact_score": 90,
            "business_impact": "VERY HIGH",
            "affected_operations": [
                "Customer payments",
                "Financial transactions",
                "Order confirmation"
            ]
        },

        "ORDER_PROCESSING_FAILURE": {
            "impact_score": 95,
            "business_impact": "VERY HIGH",
            "affected_operations": [
                "Order creation",
                "Order fulfilment",
                "Customer purchases"
            ]
        },

        "NOTIFICATION_FAILURE": {
            "impact_score": 50,
            "business_impact": "MEDIUM",
            "affected_operations": [
                "Email notifications",
                "SMS notifications",
                "Customer communication"
            ]
        },

        "NETWORK_FAILURE": {
            "impact_score": 85,
            "business_impact": "HIGH",
            "affected_operations": [
                "Network communication",
                "Application connectivity",
                "External services"
            ]
        },

        "UNKNOWN_INCIDENT": {
            "impact_score": 30,
            "business_impact": "UNKNOWN",
            "affected_operations": [
                "Requires further investigation"
            ]
        }
    }

    result = impact_rules.get(
        category,
        impact_rules["UNKNOWN_INCIDENT"]
    )

    return {
        "category": category,
        **result,
        "assessment_method": "RULE_BASED_ESTIMATION"
    }


def assess_incident_urgency(severity, impact_score):

    severity = severity.upper()

    urgency_scores = {
        "CRITICAL": 100,
        "HIGH": 80,
        "MEDIUM": 50,
        "LOW": 25,
        "UNKNOWN": 10
    }

    severity_score = urgency_scores.get(severity, 10)

    urgency_score = round(
        (severity_score * 0.6) +
        (impact_score * 0.4),
        2
    )

    if urgency_score >= 85:
        urgency_level = "IMMEDIATE"

    elif urgency_score >= 65:
        urgency_level = "HIGH"

    elif urgency_score >= 40:
        urgency_level = "MODERATE"

    else:
        urgency_level = "LOW"

    return {
        "severity": severity,
        "severity_score": severity_score,
        "business_impact_score": impact_score,
        "urgency_score": urgency_score,
        "urgency_level": urgency_level,
        "assessment_method": "RULE_BASED"
    }


def assess_recovery_risk(category):

    risk_rules = {
        "DATABASE_FAILURE": {
            "risk_score": 95,
            "risk_level": "VERY HIGH",
            "potential_risks": [
                "Potential data corruption",
                "Database service interruption",
                "Transaction inconsistency"
            ]
        },

        "PAYMENT_FAILURE": {
            "risk_score": 85,
            "risk_level": "HIGH",
            "potential_risks": [
                "Duplicate transactions",
                "Payment interruption",
                "Financial reconciliation errors"
            ]
        },

        "ORDER_PROCESSING_FAILURE": {
            "risk_score": 80,
            "risk_level": "HIGH",
            "potential_risks": [
                "Duplicate orders",
                "Order data inconsistency",
                "Processing interruption"
            ]
        },

        "NOTIFICATION_FAILURE": {
            "risk_score": 35,
            "risk_level": "LOW",
            "potential_risks": [
                "Delayed customer notifications",
                "Missed communication"
            ]
        },

        "NETWORK_FAILURE": {
            "risk_score": 75,
            "risk_level": "HIGH",
            "potential_risks": [
                "Service connectivity interruption",
                "Communication failure"
            ]
        },

        "UNKNOWN_INCIDENT": {
            "risk_score": 50,
            "risk_level": "UNKNOWN",
            "potential_risks": [
                "Recovery risks require investigation"
            ]
        }
    }

    result = risk_rules.get(
        category,
        risk_rules["UNKNOWN_INCIDENT"]
    )

    return {
        "category": category,
        **result,
        "assessment_method": "RULE_BASED_ESTIMATION",
        "human_approval_required": True,
        "automatic_execution": False
    }


def calculate_incident_priority(severity):

    priority_scores = {
        "CRITICAL": 100,
        "HIGH": 75,
        "MEDIUM": 50,
        "LOW": 25,
        "UNKNOWN": 10
    }

    severity = severity.upper()

    score = priority_scores.get(severity, 10)

    if score >= 100:
        priority = "URGENT"

    elif score >= 75:
        priority = "HIGH"

    elif score >= 50:
        priority = "MEDIUM"

    else:
        priority = "LOW"

    return {
        "severity": severity,
        "priority_score": score,
        "priority_level": priority
    }


def calculate_root_cause_confidence(
    hypotheses,
    correlations,
    dependency_results
):

    confidence_results = []

    for item in hypotheses:

        log = item["incident_log"].lower()

        direct_evidence = 60

        temporal_bonus = 0

        for correlation in correlations:

            if (
                correlation["incident_1"] == item["incident_log"]
                or correlation["incident_2"] == item["incident_log"]
            ) and correlation["temporally_related"]:

                temporal_bonus = 10
                break

        dependency_bonus = 0

        for dependency in dependency_results:

            service = dependency["affected_service"]

            if service.lower().replace("_", " ") in log:

                if dependency["possible_dependencies"]:
                    dependency_bonus = 5

                break

        score = min(
            direct_evidence + temporal_bonus + dependency_bonus,
            75
        )

        confidence_results.append({
            "incident": item["incident_log"],
            "evidence_score": score,
            "direct_evidence_points": direct_evidence,
            "temporal_bonus": temporal_bonus,
            "dependency_bonus": dependency_bonus,
            "score_type": "HEURISTIC_NOT_PROBABILITY"
        })

    return confidence_results


def calculate_stage37_analytics(records, bottlenecks, optimizations):

    total = len(records)

    approval_distribution = Counter(
        item["approval_status"] for item in records
    )

    decision_distribution = Counter(
        item["decision"] for item in records
    )

    pending = approval_distribution.get("PENDING", 0)

    approved = approval_distribution.get("APPROVED", 0)

    return {

        "total_incidents": total,

        "pending_approvals": pending,

        "approved_incidents": approved,

        "approval_completion_rate": (
            round((approved / total) * 100, 2)
            if total else 0
        ),

        "pending_approval_rate": (
            round((pending / total) * 100, 2)
            if total else 0
        ),

        "decision_distribution": dict(decision_distribution),

        "approval_distribution": dict(approval_distribution),

        "bottleneck_count": len(
            bottlenecks["detected_bottlenecks"]
        ),

        "optimization_recommendations": len(optimizations),

        "automatic_execution_count": sum(
            1 for item in records
            if item["execution_allowed"] is True
        )

    }


def classify_incident(incident):

    incident = incident.lower()

    if any(word in incident for word in [
        "database", "sql", "query", "db connection"
    ]):
        category = "DATABASE_FAILURE"

    elif any(word in incident for word in [
        "payment", "transaction", "billing"
    ]):
        category = "PAYMENT_FAILURE"

    elif any(word in incident for word in [
        "order", "checkout", "processing"
    ]):
        category = "ORDER_PROCESSING_FAILURE"

    elif any(word in incident for word in [
        "notification", "email", "sms"
    ]):
        category = "NOTIFICATION_FAILURE"

    elif any(word in incident for word in [
        "network", "connection timeout", "dns"
    ]):
        category = "NETWORK_FAILURE"

    else:
        category = "UNKNOWN_INCIDENT"

    return {
        "incident": incident,
        "category": category,
        "classification_method": "RULE_BASED"
    }


def correlate_incidents(hypotheses):

    correlations = []

    for i in range(len(hypotheses)):

        for j in range(i + 1, len(hypotheses)):

            first = hypotheses[i]
            second = hypotheses[j]

            time1 = datetime.strptime(
                first["incident_log"][:19],
                "%Y-%m-%d %H:%M:%S"
            )

            time2 = datetime.strptime(
                second["incident_log"][:19],
                "%Y-%m-%d %H:%M:%S"
            )

            time_difference = abs(
                (time2 - time1).total_seconds()
            )

            correlations.append({
                "incident_1": first["incident_log"],
                "incident_2": second["incident_log"],
                "time_difference_seconds": time_difference,
                "temporally_related": time_difference <= 120,
                "correlation_status": "TEMPORAL_PROXIMITY_ONLY"
            })

    return correlations


def correlate_root_cause(category):

    root_cause_map = {

        "DATABASE_FAILURE": [
            "Database connection failure",
            "Database service unavailable",
            "Database timeout"
        ],

        "PAYMENT_FAILURE": [
            "Payment gateway failure",
            "Transaction processing delay",
            "Payment service unavailable"
        ],

        "ORDER_PROCESSING_FAILURE": [
            "Order service failure",
            "Checkout processing error",
            "Order database communication failure"
        ],

        "NOTIFICATION_FAILURE": [
            "Email delivery failure",
            "SMS service unavailable",
            "Notification service error"
        ],

        "NETWORK_FAILURE": [
            "Network connectivity failure",
            "DNS resolution failure",
            "Connection timeout"
        ],

        "UNKNOWN_INCIDENT": [
            "Root cause requires further investigation"
        ]
    }

    possible_causes = root_cause_map.get(
        category,
        root_cause_map["UNKNOWN_INCIDENT"]
    )

    return {
        "incident_category": category,
        "possible_root_causes": possible_causes,
        "investigation_required": True,
        "correlation_method": "RULE_BASED"
    }


def create_approval_request(integrated_result):

    approval_request = {

        "incident": integrated_result["incident"],

        "recommended_action": integrated_result["recommended_action"],

        "final_decision": integrated_result["final_decision"],

        "recovery_risk": integrated_result["recovery_risk"],

        "approval_status": "PENDING",

        "approved_by": None,

        "execution_allowed": False,

        "automatic_execution": False,

        "execution_mode": "SIMULATION_ONLY"

    }

    return approval_request


def detect_response_bottlenecks(performance_records):

    bottlenecks = []

    pending_count = 0
    approved_count = 0
    blocked_count = 0

    for record in performance_records:

        if record["approval_status"] == "PENDING":

            pending_count += 1

        elif record["approval_status"] == "APPROVED":

            approved_count += 1

        if record["execution_allowed"] is False:

            blocked_count += 1

    if pending_count > 0:

        bottlenecks.append({

            "bottleneck": "HUMAN_APPROVAL_WAITING",

            "affected_incidents": pending_count,

            "severity": "HIGH",

            "recommendation": (
                "Review pending approval requests "
                "and establish a clear approval workflow."
            )

        })

    if blocked_count > 0:

        bottlenecks.append({

            "bottleneck": "EXECUTION_NOT_AUTHORIZED",

            "affected_incidents": blocked_count,

            "severity": "INFORMATIONAL",

            "recommendation": (
                "Confirm investigation findings and "
                "obtain appropriate authorization before recovery."
            )

        })

    return {

        "total_incidents": len(performance_records),

        "pending_approvals": pending_count,

        "approved_incidents": approved_count,

        "execution_blocked": blocked_count,

        "detected_bottlenecks": bottlenecks

    }


def detect_root_cause_hypotheses(evidence_records):

    hypotheses = []

    for evidence in evidence_records:

        possible_causes = []

        if evidence["database_signal"] and evidence["failure_signal"]:
            possible_causes = [
                "Database service may be unavailable",
                "Database connection may have timed out",
                "Network communication with database may have failed"
            ]

        elif evidence["payment_signal"] and evidence["failure_signal"]:
            possible_causes = [
                "Payment gateway may be experiencing delays",
                "Payment service dependency may be slow",
                "Network latency may be affecting transactions"
            ]

        elif evidence["order_signal"] and evidence["failure_signal"]:
            possible_causes = [
                "Order processing service may be unavailable",
                "A downstream service dependency may have failed",
                "Database or payment dependency may be affecting order processing"
            ]

        elif evidence["notification_signal"] and evidence["failure_signal"]:
            possible_causes = [
                "Notification service may have failed",
                "Email or SMS provider may be unavailable",
                "Messaging network may be experiencing problems"
            ]

        if possible_causes:

            hypotheses.append({
                "incident_log": evidence["log"],
                "severity": evidence["severity"],
                "possible_root_causes": possible_causes,
                "status": "UNCONFIRMED_HYPOTHESES"
            })

    return hypotheses


def extract_incident_evidence(logs):

    evidence_records = []

    for log in logs:

        log_lower = log.lower()

        severity_match = re.search(
            r'\b(INFO|WARNING|ERROR|CRITICAL)\b',
            log,
            re.IGNORECASE
        )

        severity = (
            severity_match.group(1).upper()
            if severity_match else "UNKNOWN"
        )

        timestamp_match = re.search(
            r'\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}',
            log
        )

        timestamp = (
            timestamp_match.group(0)
            if timestamp_match else "UNKNOWN"
        )

        evidence = {

            "log": log,

            "timestamp": timestamp,

            "severity": severity,

            "database_signal": any(
                word in log_lower
                for word in ["database", "sql", "query"]
            ),

            "payment_signal": any(
                word in log_lower
                for word in ["payment", "transaction"]
            ),

            "order_signal": any(
                word in log_lower
                for word in ["order", "checkout"]
            ),

            "notification_signal": any(
                word in log_lower
                for word in ["notification", "email", "sms"]
            ),

            "failure_signal": any(
                word in log_lower
                for word in [
                    "failed",
                    "failure",
                    "unavailable",
                    "delayed",
                    "timeout"
                ]
            )

        }

        evidence_records.append(evidence)

    return evidence_records


def forecast_incident_risks(trend_results):

    risk_forecasts = []

    for item in trend_results:

        category = item["incident_category"]
        count = item["occurrence_count"]

        if count >= 5:
            risk_score = 90
            risk_level = "VERY_HIGH"

        elif count >= 3:
            risk_score = 75
            risk_level = "HIGH"

        elif count >= 2:
            risk_score = 50
            risk_level = "MODERATE"

        else:
            risk_score = 20
            risk_level = "LOW"

        risk_forecasts.append({

            "incident_category": category,

            "historical_occurrences": count,

            "risk_score": risk_score,

            "risk_level": risk_level,

            "forecast_type": "RULE_BASED_ESTIMATE",

            "human_investigation_required": True

        })

    return risk_forecasts


def generate_intelligent_recommendation(incident, severity):

    classification = classify_incident(incident)

    category = classification["category"]

    priority = calculate_incident_priority(severity)

    root_cause = correlate_root_cause(category)

    recommendations = {
        "DATABASE_FAILURE": "INVESTIGATE_DATABASE_SERVICE",
        "PAYMENT_FAILURE": "INVESTIGATE_PAYMENT_GATEWAY",
        "ORDER_PROCESSING_FAILURE": "INVESTIGATE_ORDER_SERVICE",
        "NOTIFICATION_FAILURE": "INVESTIGATE_NOTIFICATION_SERVICE",
        "NETWORK_FAILURE": "INVESTIGATE_NETWORK_CONNECTIVITY",
        "UNKNOWN_INCIDENT": "PERFORM_GENERAL_INVESTIGATION"
    }

    recommendation = recommendations[category]

    if priority["priority_level"] == "URGENT":
        response_priority = "IMMEDIATE_INVESTIGATION"

    elif priority["priority_level"] == "HIGH":
        response_priority = "HIGH_PRIORITY_INVESTIGATION"

    else:
        response_priority = "SCHEDULED_INVESTIGATION"

    return {
        "incident": incident,
        "category": category,
        "severity": severity.upper(),
        "priority_score": priority["priority_score"],
        "priority_level": priority["priority_level"],
        "recommended_action": recommendation,
        "response_priority": response_priority,
        "possible_root_causes": root_cause["possible_root_causes"],
        "human_approval_required": True,
        "automatic_execution": False,
        "execution_mode": "SIMULATION_ONLY"
    }


def generate_proactive_alerts(risk_forecasts):

    alerts = []

    priority_mapping = {
        "VERY_HIGH": ("CRITICAL", "Immediate investigation recommended."),
        "HIGH": ("HIGH", "Investigate recurring incident patterns."),
        "MODERATE": ("MEDIUM", "Monitor this incident category closely."),
        "LOW": ("LOW", "Continue routine monitoring."),
        "UNKNOWN": ("LOW", "Further investigation is required.")
    }

    for forecast in risk_forecasts:

        risk_level = forecast.get("risk_level", "UNKNOWN").upper()

        priority, message = priority_mapping.get(
            risk_level,
            ("LOW", "Further investigation is required.")
        )

        alerts.append({
            "incident_category": forecast["incident_category"],
            "risk_score": forecast["risk_score"],
            "alert_priority": priority,
            "alert_message": message,
            "human_approval_required": True,
            "automatic_execution": False
        })

    return alerts


def generate_proactive_recommendations(alerts):

    recommendations = {

        "DATABASE_FAILURE":
            "Inspect database connections, query errors, and database availability.",

        "PAYMENT_FAILURE":
            "Inspect payment gateway response times and transaction failures.",

        "ORDER_PROCESSING_FAILURE":
            "Inspect order processing logs and service dependencies.",

        "NOTIFICATION_FAILURE":
            "Inspect email, SMS, and notification provider delivery logs.",

        "NETWORK_FAILURE":
            "Inspect network connectivity, DNS resolution, and timeout errors."

    }

    results = []

    for alert in alerts:

        category = alert["incident_category"]

        action = recommendations.get(
            category,
            "Perform general incident investigation."
        )

        results.append({

            "incident_category": category,

            "alert_priority": alert["alert_priority"],

            "recommended_investigation": action,

            "human_approval_required": True,

            "automatic_execution": False,

            "execution_mode": "SIMULATION_ONLY"

        })

    return results


def get_historical_recommendation(new_incident):

    new_category_result = classify_incident(new_incident)

    new_category = new_category_result["category"]

    matching_incidents = [
        item for item in enriched_historical_incidents
        if item["category"]["category"] == new_category
    ]

    if matching_incidents:

        best_match = matching_incidents[0]

        return {
            "new_incident": new_incident,
            "matched_category": new_category,
            "historical_match": best_match["incident"],
            "recommended_action": best_match["recommended_action"],
            "match_status": "HISTORICAL_CATEGORY_MATCH",
            "human_approval_required": True,
            "automatic_execution": False
        }

    return {
        "new_incident": new_incident,
        "matched_category": new_category,
        "historical_match": None,
        "recommended_action": "PERFORM_GENERAL_INVESTIGATION",
        "match_status": "NO_HISTORICAL_CATEGORY_MATCH",
        "human_approval_required": True,
        "automatic_execution": False
    }


def identify_incident_category(log):

    log = log.lower()

    if "database" in log or "sql" in log:
        return "DATABASE_FAILURE"

    elif "payment" in log or "transaction" in log:
        return "PAYMENT_FAILURE"

    elif "order" in log or "checkout" in log:
        return "ORDER_PROCESSING_FAILURE"

    elif "notification" in log or "email" in log or "sms" in log:
        return "NOTIFICATION_FAILURE"

    return "UNKNOWN_INCIDENT"


def infer_incident_severity(incident):

    incident = incident.lower()

    if any(word in incident for word in [
        "unavailable", "critical", "service down"
    ]):
        return "CRITICAL"

    elif any(word in incident for word in [
        "database", "connection failed", "database timeout"
    ]):
        return "HIGH"

    elif any(word in incident for word in [
        "payment", "delayed", "notification"
    ]):
        return "MEDIUM"

    else:
        return "UNKNOWN"


def integrate_recovery_recommendation(incident, severity):

    # Get Stage 31 recovery recommendation
    recommendation = generate_intelligent_recommendation(
        incident,
        severity
    )

    # Get Stage 32 decision
    decision = make_incident_decision(
        incident,
        severity
    )

    return {

        "incident": incident,

        "category": recommendation["category"],

        "severity": severity.upper(),

        "recommended_action": recommendation["recommended_action"],

        "decision_score": decision["decision_score"],

        "final_decision": decision["final_decision"],

        "recovery_risk": decision["recovery_risk"],

        "human_approval_required": True,

        "automatic_execution": False,

        "execution_mode": "SIMULATION_ONLY"

    }


def make_incident_decision(incident, severity):

    classification = classify_incident(incident)

    category = classification["category"]

    priority = calculate_incident_priority(severity)

    business = assess_business_impact(category)

    urgency = assess_incident_urgency(
        severity,
        business["impact_score"]
    )

    recovery_risk = assess_recovery_risk(category)

    decision_score = round(
        (
            urgency["urgency_score"] * 0.50
            + business["impact_score"] * 0.30
            + priority["priority_score"] * 0.20
        ),
        2
    )

    if decision_score >= 85:
        decision = "IMMEDIATE_INVESTIGATION"

    elif decision_score >= 65:
        decision = "HIGH_PRIORITY_INVESTIGATION"

    elif decision_score >= 40:
        decision = "SCHEDULED_INVESTIGATION"

    else:
        decision = "MONITOR_AND_INVESTIGATE"

    return {
        "incident": incident,
        "category": category,
        "severity": severity.upper(),
        "decision_score": decision_score,
        "business_impact": business["business_impact"],
        "urgency_level": urgency["urgency_level"],
        "recovery_risk": recovery_risk["risk_level"],
        "final_decision": decision,
        "human_approval_required": True,
        "automatic_execution": False,
        "execution_mode": "SIMULATION_ONLY"
    }


def measure_response_performance(incident_results):

    performance_records = []

    for incident in incident_results:

        approval_status = incident.get(
            "approval_status", "PENDING"
        )

        execution_allowed = incident.get(
            "execution_allowed", False
        )

        performance_records.append({

            "incident_category": incident["incident_category"],

            "decision": incident["final_decision"],

            "approval_status": approval_status,

            "execution_allowed": execution_allowed,

            "response_status": (
                "AWAITING_HUMAN_APPROVAL"
                if approval_status == "PENDING"
                else "REVIEWED"
            ),

            "automatic_execution": False

        })

    return performance_records


def optimize_incident_response(bottleneck_results):

    optimization_recommendations = []

    for bottleneck in bottleneck_results["detected_bottlenecks"]:

        if bottleneck["bottleneck"] == "HUMAN_APPROVAL_WAITING":

            recommendation = (
                "Introduce an organized approval queue, "
                "clear priority levels, and timely reviewer notifications."
            )

        elif bottleneck["bottleneck"] == "EXECUTION_NOT_AUTHORIZED":

            recommendation = (
                "Improve investigation documentation, "
                "approval tracking, and authorization visibility."
            )

        else:

            recommendation = (
                "Review the incident response workflow "
                "for possible efficiency improvements."
            )

        optimization_recommendations.append({

            "identified_bottleneck": bottleneck["bottleneck"],

            "affected_incidents": bottleneck["affected_incidents"],

            "optimization_recommendation": recommendation,

            "human_approval_required": True,

            "automatic_execution": False

        })

    return optimization_recommendations


def orchestrate_incident(incident, severity):

    # 1. Incident classification
    classification = classify_incident(incident)
    category = classification["category"]

    # 2. Priority assessment
    priority = calculate_incident_priority(severity)

    # 3. Business impact assessment
    business = assess_business_impact(category)

    # 4. Urgency assessment
    urgency = assess_incident_urgency(
        severity,
        business["impact_score"]
    )

    # 5. Recovery risk assessment
    recovery = assess_recovery_risk(category)

    # 6. Final decision
    decision = make_incident_decision(
        incident,
        severity
    )

    # 7. Generate intelligent recommendation
    recommendation = generate_intelligent_recommendation(
        incident,
        severity
    )

    # 8. Identify possible root causes
    root_causes = correlate_root_cause(category)

    # 9. Human-readable investigation guidance
    guidance = {
        "DATABASE_FAILURE": [
            "Check database service availability and health.",
            "Review database connection errors and service logs.",
            "Verify database connectivity and configuration.",
            "Investigate connection timeouts and connection pool usage."
        ],
        "PAYMENT_FAILURE": [
            "Check payment gateway availability.",
            "Review failed transaction logs.",
            "Investigate payment service connectivity.",
            "Verify transaction processing status."
        ],
        "ORDER_PROCESSING_FAILURE": [
            "Inspect order service health.",
            "Review checkout and order processing logs.",
            "Investigate communication between order and database services."
        ],
        "NOTIFICATION_FAILURE": [
            "Check email and SMS provider availability.",
            "Review notification delivery logs.",
            "Investigate failed notification requests."
        ],
        "NETWORK_FAILURE": [
            "Check network connectivity.",
            "Investigate DNS resolution errors.",
            "Review connection timeout logs."
        ],
        "UNKNOWN_INCIDENT": [
            "Collect relevant application logs.",
            "Investigate the affected service.",
            "Identify the underlying cause before attempting recovery."
        ]
    }

    return {
        "incident": incident,
        "category": category,
        "severity": severity.upper(),
        "priority_score": priority["priority_score"],
        "business_impact": business["business_impact"],
        "urgency_level": urgency["urgency_level"],
        "recovery_risk": recovery["risk_level"],
        "final_decision": decision["final_decision"],

        # Original decision retained
        "recommended_action": decision["final_decision"],

        # New recommendation intelligence
        "recommended_action_code": recommendation["recommended_action"],
        "recommended_action_text": (
            "Investigate the " + category.replace("_", " ").lower()
            + " and identify the underlying cause."
        ),
        "possible_root_causes": root_causes["possible_root_causes"],
        "recovery_guidance": guidance.get(
            category,
            guidance["UNKNOWN_INCIDENT"]
        ),

        "human_approval_required": True,
        "automatic_execution": False,
        "automatic_production_changes": False,
        "execution_mode": "SIMULATION_ONLY"
    }


# ==========================================
# STAGE 42: LIVE INCIDENT CORRELATION
# ==========================================

STAGE35_SERVICE_DEPENDENCIES = {
    "DATABASE_SERVICE": [
        "ORDER_PROCESSING_SERVICE",
        "PAYMENT_GATEWAY"
    ],
    "PAYMENT_GATEWAY": [
        "DATABASE_SERVICE",
        "ORDER_PROCESSING_SERVICE"
    ],
    "ORDER_PROCESSING_SERVICE": [
        "DATABASE_SERVICE",
        "PAYMENT_GATEWAY",
        "NOTIFICATION_SERVICE"
    ],
    "NOTIFICATION_SERVICE": [
        "ORDER_PROCESSING_SERVICE"
    ]
}


def correlate_live_incidents(records, window_seconds=300):

    from datetime import datetime, timezone

    results = []

    service_keywords = {
        "DATABASE_SERVICE": ["database", "sql", "db connection"],
        "PAYMENT_GATEWAY": ["payment", "transaction"],
        "ORDER_PROCESSING_SERVICE": ["order", "checkout"],
        "NOTIFICATION_SERVICE": ["notification", "email", "sms"]
    }

    prepared = []

    for record in records:

        if not isinstance(record, dict):
            continue

        incident = record.get("incident", "")
        timestamp = record.get("timestamp")

        if not incident or not timestamp:
            continue

        try:
            event_time = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )

            if event_time.tzinfo is None:
                event_time = event_time.replace(
                    tzinfo=timezone.utc
                )

        except (ValueError, TypeError):
            continue

        text = incident.lower()

        services = [
            service
            for service, keywords in service_keywords.items()
            if any(word in text for word in keywords)
        ]

        prepared.append({
            "incident": incident,
            "timestamp": event_time,
            "category": identify_incident_category(incident),
            "services": services
        })

    for i in range(len(prepared)):

        for j in range(i + 1, len(prepared)):

            first = prepared[i]
            second = prepared[j]

            time_difference = abs(
                (first["timestamp"] - second["timestamp"]).total_seconds()
            )

            shared_services = list(
                set(first["services"]) & set(second["services"])
            )

            shared_dependencies = []

            for service in first["services"]:
                dependencies = STAGE35_SERVICE_DEPENDENCIES.get(
                    service, []
                )

                for dependency in dependencies:
                    if dependency in second["services"]:
                        shared_dependencies.append(dependency)

            temporally_related = time_difference <= window_seconds

            if temporally_related or shared_services or shared_dependencies:

                results.append({
                    "incident_1": first["incident"],
                    "incident_2": second["incident"],
                    "category_1": first["category"],
                    "category_2": second["category"],
                    "time_difference_seconds": time_difference,
                    "shared_services": shared_services,
                    "shared_dependencies": list(set(shared_dependencies)),
                    "temporally_related": temporally_related,
                    "correlation_status": "POSSIBLE_RELATIONSHIP",
                    "investigation_required": True,
                    "automatic_execution": False,
                    "execution_mode": "SIMULATION_ONLY"
                })

    return results



# STAGE 42: REFINED INCIDENT CORRELATION

def correlate_live_incidents(records, window_seconds=900):

    from datetime import datetime, timezone

    service_keywords = {
        "DATABASE_SERVICE": ["database", "sql", "db connection"],
        "PAYMENT_GATEWAY": ["payment", "transaction"],
        "ORDER_PROCESSING_SERVICE": ["order", "checkout"],
        "NOTIFICATION_SERVICE": ["notification", "email", "sms"]
    }

    prepared = []

    for record in records:

        incident = record.get("incident", "")
        timestamp = record.get("timestamp")

        if not incident or not timestamp:
            continue

        try:
            event_time = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )

            if event_time.tzinfo is None:
                event_time = event_time.replace(
                    tzinfo=timezone.utc
                )
        except (ValueError, TypeError):
            continue

        text = incident.lower()

        services = [
            service for service, keywords in service_keywords.items()
            if any(word in text for word in keywords)
        ]

        prepared.append({
            "incident": incident,
            "timestamp": event_time,
            "category": identify_incident_category(incident),
            "services": services
        })

    correlations = []

    for i in range(len(prepared)):
        for j in range(i + 1, len(prepared)):

            first = prepared[i]
            second = prepared[j]

            difference = abs(
                (first["timestamp"] - second["timestamp"]).total_seconds()
            )

            if difference > window_seconds:
                continue

            shared = list(
                set(first["services"]) & set(second["services"])
            )

            dependencies = []

            for service in first["services"]:
                dependencies.extend(
                    dependency
                    for dependency in STAGE35_SERVICE_DEPENDENCIES.get(service, [])
                    if dependency in second["services"]
                )

            for service in second["services"]:
                dependencies.extend(
                    dependency
                    for dependency in STAGE35_SERVICE_DEPENDENCIES.get(service, [])
                    if dependency in first["services"]
                )

            same_category = first["category"] == second["category"]

            if not (shared or dependencies or same_category):
                continue

            correlations.append({
                "incident_1": first["incident"],
                "incident_2": second["incident"],
                "category_1": first["category"],
                "category_2": second["category"],
                "time_difference_seconds": difference,
                "shared_services": shared,
                "shared_dependencies": list(set(dependencies)),
                "same_category": same_category,
                "correlation_status": "POSSIBLE_RELATIONSHIP",
                "investigation_required": True,
                "automatic_execution": False,
                "execution_mode": "SIMULATION_ONLY"
            })

    return correlations



# ==========================================
# STAGE 43: AUTOMATED ROOT-CAUSE INVESTIGATION
# ==========================================

def investigate_live_root_causes(records, window_seconds=900):

    correlations = correlate_live_incidents(
        records,
        window_seconds=window_seconds
    )

    evidence_records = []

    for record in records:

        if not isinstance(record, dict):
            continue

        log = record.get("incident", "")

        if not log:
            continue

        text = log.lower()

        category = identify_incident_category(log)

        evidence_records.append({
            "log": log,
            "severity": record.get("severity", "UNKNOWN"),
            "database_signal": any(
                word in text for word in ["database", "sql", "db connection"]
            ),
            "payment_signal": any(
                word in text for word in ["payment", "transaction"]
            ),
            "order_signal": any(
                word in text for word in ["order", "checkout"]
            ),
            "notification_signal": any(
                word in text for word in ["notification", "email", "sms"]
            ),
            "failure_signal": any(
                word in text for word in [
                    "fail", "unavailable", "timeout",
                    "error", "critical", "delay"
                ]
            ),
            "category": category
        })

    hypotheses = detect_root_cause_hypotheses(evidence_records)

    investigation_results = []

    for hypothesis in hypotheses:

        incident = hypothesis["incident_log"]
        category = identify_incident_category(incident)

        related = [
            item for item in correlations
            if item["incident_1"] == incident
            or item["incident_2"] == incident
        ]

        service = {
            "DATABASE_FAILURE": "DATABASE_SERVICE",
            "PAYMENT_FAILURE": "PAYMENT_GATEWAY",
            "ORDER_PROCESSING_FAILURE": "ORDER_PROCESSING_SERVICE",
            "NOTIFICATION_FAILURE": "NOTIFICATION_SERVICE"
        }.get(category)

        dependencies = (
            STAGE35_SERVICE_DEPENDENCIES.get(service, [])
            if service else []
        )

        direct_evidence = 60
        temporal_bonus = 10 if related else 0
        dependency_bonus = 5 if dependencies else 0

        confidence = min(
            direct_evidence + temporal_bonus + dependency_bonus,
            75
        )

        root_cause_analysis = correlate_root_cause(category)

        investigation_results.append({
            "incident": incident,
            "category": category,
            "severity": hypothesis["severity"],
            "possible_root_causes": hypothesis["possible_root_causes"],
            "root_cause_candidates": root_cause_analysis["possible_root_causes"],
            "supporting_evidence": {
                "incident_signals": True,
                "related_incidents": len(related),
                "affected_service": service,
                "possible_dependencies": dependencies
            },
            "confidence_score": confidence,
            "confidence_type": "HEURISTIC_NOT_PROBABILITY",
            "investigation_status": "UNCONFIRMED",
            "human_approval_required": True,
            "automatic_execution": False,
            "execution_mode": "SIMULATION_ONLY"
        })

    return {
        "investigation_count": len(investigation_results),
        "investigations": investigation_results,
        "correlation_count": len(correlations),
        "execution_mode": "SIMULATION_ONLY",
        "automatic_execution": False,
        "human_approval_required": True
    }



# ==========================================
# STAGE 44: AI-GENERATED CODE REPAIR
# ==========================================

def generate_repair(incident, target_file):
    """
    Generate a proposed code repair.
    Never modifies project files automatically.
    """

    import os
    import json
    import requests
    from pathlib import Path

    allowed_files = {
        "engine.py",
        "main.py",
        "incident_dashboard.py"
    }

    if target_file not in allowed_files:
        raise ValueError("Target file is not approved.")

    file_path = Path(target_file)

    if not file_path.is_file():
        raise FileNotFoundError("Target file does not exist.")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")

    source_code = file_path.read_text()[-8000:]

    if len(source_code) > 8000:
        raise ValueError("Target file exceeds repair size limit.")

    prompt = f"""
You are a senior Python software repair engineer.

Analyze this production incident:
{incident}

Review this Python source code:
{source_code}

Propose a minimal, safe code repair.

Return JSON only:
{{
  "problem": "identified problem",
  "explanation": "why the repair is needed",
  "proposed_code": "complete replacement code",
  "tests_required": ["test descriptions"],
  "risk_level": "LOW, MEDIUM, or HIGH"
}}

Do not claim the repair has been tested.
Do not execute or apply any changes.
"""

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-oss-120b",
            "messages": [
                {
                    "role": "system",
                    "content": "You generate cautious Python repair proposals."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "response_format": {"type": "json_object"}
        },
        timeout=90
    )

    if not response.ok:
        raise RuntimeError(f"Groq API error {response.status_code}: {response.text[:1500]}")

    result = response.json()
    proposal = json.loads(
        result["choices"][0]["message"]["content"]
    )

    return {
        "incident": incident,
        "target_file": target_file,
        "proposal": proposal,
        "repair_status": "PROPOSED_NOT_APPLIED",
        "human_approval_required": True,
        "automatic_execution": False,
        "execution_mode": "SIMULATION_ONLY"
    }



# ==========================================
# STAGE 45: AUTOMATED REPAIR TESTING
# ==========================================

def test_repair_proposal(proposed_code):

    import ast

    results = {
        "syntax_valid": False,
        "code_not_empty": bool(proposed_code.strip()),
        "dangerous_operations": [],
        "tests_passed": False,
        "human_approval_required": True,
        "automatic_execution": False,
        "execution_mode": "SIMULATION_ONLY"
    }

    if not proposed_code.strip():
        return results

    try:
        tree = ast.parse(proposed_code)
        results["syntax_valid"] = True
    except SyntaxError as error:
        results["syntax_error"] = str(error)
        return results

    dangerous = {
        "exec", "eval", "os.system",
        "subprocess.run", "subprocess.Popen"
    }

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = (
                node.func.id
                if isinstance(node.func, ast.Name)
                else ast.unparse(node.func)
            )

            if name in dangerous:
                results["dangerous_operations"].append(name)

    results["tests_passed"] = (
        results["syntax_valid"]
        and results["code_not_empty"]
        and not results["dangerous_operations"]
    )

    return results



# ==========================================
# STAGE 46: AUTOMATED GITHUB PULL REQUESTS
# ==========================================

def create_repair_pull_request(
    target_file,
    proposed_code,
    incident,
    approved=False
):
    import os
    import re
    import base64
    import requests
    import ast

    if approved is not True:
        raise PermissionError(
            "Human approval is required before creating a repair PR."
        )

    allowed_files = {
        "engine.py",
        "main.py",
        "incident_dashboard.py"
    }

    if target_file not in allowed_files:
        raise ValueError("Target file is not approved.")

    if not isinstance(proposed_code, str) or not proposed_code.strip():
        raise ValueError("Proposed code is empty.")

    if len(proposed_code) > 50000:
        raise ValueError("Proposed code exceeds size limit.")

    ast.parse(proposed_code)

    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not configured.")

    owner = "elit-doings"
    repo = "autonomous-pr-incident-resolver"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    api = f"https://api.github.com/repos/{owner}/{repo}"

    branch = "ai-repair/" + re.sub(
        r"[^a-z0-9-]", "-",
        incident.lower()
    )[:35].strip("-")

    # Get main branch
    response = requests.get(
        f"{api}/git/ref/heads/main",
        headers=headers,
        timeout=30
    )
    response.raise_for_status()

    main_sha = response.json()["object"]["sha"]

    # Create repair branch
    response = requests.post(
        f"{api}/git/refs",
        headers=headers,
        json={
            "ref": f"refs/heads/{branch}",
            "sha": main_sha
        },
        timeout=30
    )
    response.raise_for_status()

    # Get existing file SHA
    response = requests.get(
        f"{api}/contents/{target_file}",
        headers=headers,
        params={"ref": branch},
        timeout=30
    )
    response.raise_for_status()

    file_sha = response.json()["sha"]

    # Upload proposed replacement
    encoded = base64.b64encode(
        proposed_code.encode("utf-8")
    ).decode("utf-8")

    response = requests.put(
        f"{api}/contents/{target_file}",
        headers=headers,
        json={
            "message": f"Propose AI repair for {target_file}",
            "content": encoded,
            "sha": file_sha,
            "branch": branch
        },
        timeout=30
    )
    response.raise_for_status()

    # Create pull request
    response = requests.post(
        f"{api}/pulls",
        headers=headers,
        json={
            "title": f"AI repair proposal: {incident[:70]}",
            "head": branch,
            "base": "main",
            "body": (
                "## Automated Repair Proposal\n\n"
                f"Incident: {incident}\n\n"
                "Python syntax validation passed. "
                "Runtime tests and human code review are required.\n\n"
                "Automatic merging is disabled.\n\n"
                "Execution mode: SIMULATION_ONLY."
            )
        },
        timeout=30
    )
    response.raise_for_status()

    pull_request = response.json()

    return {
        "pull_request_number": pull_request["number"],
        "pull_request_url": pull_request["html_url"],
        "branch": branch,
        "status": "OPEN",
        "human_review_required": True,
        "automatic_merge": False,
        "execution_mode": "SIMULATION_ONLY"
    }



# ==========================================
# STAGE 46B: SAFE REPAIR PROPOSAL STORAGE
# ==========================================

def save_repair_proposal(proposed_code, incident):

    import ast
    from pathlib import Path
    import re
    import json
    from datetime import datetime, timezone

    if not isinstance(proposed_code, str) or not proposed_code.strip():
        raise ValueError("Repair proposal is empty.")

    if len(proposed_code) > 50000:
        raise ValueError("Repair proposal exceeds size limit.")

    ast.parse(proposed_code)

    folder = Path("repair_proposals")
    folder.mkdir(exist_ok=True)

    proposal_id = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")

    filename = folder / f"repair_{proposal_id}.json"

    record = {
        "proposal_id": proposal_id,
        "incident": incident,
        "proposed_code": proposed_code,
        "status": "PENDING_HUMAN_REVIEW",
        "human_approval_required": True,
        "automatic_application": False,
        "execution_mode": "SIMULATION_ONLY"
    }

    filename.write_text(json.dumps(record, indent=2))

    return {
        "proposal_id": proposal_id,
        "proposal_file": str(filename),
        "status": "PENDING_HUMAN_REVIEW",
        "automatic_application": False,
        "execution_mode": "SIMULATION_ONLY"
    }



# ==========================================
# STAGE 47: HYBRID AUTONOMOUS EXECUTION ENGINE
# ==========================================

def evaluate_execution_policy(
    severity,
    risk_level,
    repair_tests_passed,
    proposed_action
):

    allowed_low_risk_actions = {
        "retry_connection",
        "clear_temporary_cache",
        "restart_worker"
    }

    severity = str(severity).upper()
    risk_level = str(risk_level).upper()

    decision = {
        "decision": "HUMAN_APPROVAL_REQUIRED",
        "reason": "",
        "automatic_execution": False,
        "human_approval_required": True,
        "execution_mode": "SIMULATION_ONLY"
    }

    if proposed_action not in allowed_low_risk_actions:
        decision["decision"] = "BLOCKED"
        decision["reason"] = "Action is not on the approved allowlist."
        return decision

    if severity in {"CRITICAL", "HIGH"}:
        decision["reason"] = "High-risk incident requires human approval."
        return decision

    if risk_level != "LOW":
        decision["reason"] = "Only low-risk actions are eligible."
        return decision

    if repair_tests_passed is not True:
        decision["decision"] = "BLOCKED"
        decision["reason"] = "Repair tests have not passed."
        return decision

    if severity not in {"LOW", "MEDIUM"}:
        decision["decision"] = "BLOCKED"
        decision["reason"] = "Incident severity is not approved."
        return decision

    decision["decision"] = "AUTO_ELIGIBLE"
    decision["reason"] = (
        "Approved low-risk action. Simulation only; "
        "production execution remains disabled."
    )

    return decision



# ==========================================
# STAGE 48: DEPLOYMENT & RECOVERY VERIFICATION
# ==========================================

def verify_service_recovery(
    health_status,
    incident_resolved,
    repair_tests_passed
):

    recovered = (
        health_status == "healthy"
        and incident_resolved is True
        and repair_tests_passed is True
    )

    return {
        "recovery_verified": recovered,
        "health_status": health_status,
        "incident_resolved": incident_resolved,
        "repair_tests_passed": repair_tests_passed,
        "deployment_status": (
            "RECOVERY_VERIFIED"
            if recovered else "RECOVERY_NOT_VERIFIED"
        ),
        "automatic_deployment": False,
        "human_approval_required": True,
        "execution_mode": "SIMULATION_ONLY"
    }



# ==========================================
# STAGE 49: FINAL AUTONOMOUS REMEDIATION
# ==========================================

def run_autonomous_remediation(
    incident,
    severity,
    risk_level,
    proposed_action,
    repair_tests_passed,
    health_status
):

    execution = evaluate_execution_policy(
        severity=severity,
        risk_level=risk_level,
        repair_tests_passed=repair_tests_passed,
        proposed_action=proposed_action
    )

    recovery = verify_service_recovery(
        health_status=health_status,
        incident_resolved=(
            health_status == "healthy"
        ),
        repair_tests_passed=repair_tests_passed
    )

    return {
        "incident": incident,
        "execution_decision": execution["decision"],
        "execution_reason": execution["reason"],
        "recovery_status": recovery["deployment_status"],
        "recovery_verified": recovery["recovery_verified"],
        "human_approval_required": True,
        "automatic_production_execution": False,
        "automatic_deployment": False,
        "execution_mode": "SIMULATION_ONLY",
        "overall_status": (
            "SIMULATION_SUCCESS"
            if execution["decision"] == "AUTO_ELIGIBLE"
            and recovery["recovery_verified"]
            else "HUMAN_REVIEW_REQUIRED"
        )
    }



def execute_sandbox_action(
    action,
    severity,
    risk_level,
    tests_passed
):
    """
    Execute a restricted simulation action
    inside an isolated temporary workspace.
    Never modifies production services.
    """

    import tempfile
    import json
    from pathlib import Path
    from datetime import datetime, timezone

    allowed_actions = {
        "retry_connection",
        "clear_temporary_cache",
        "restart_worker"
    }

    result = {
        "action": action,
        "execution_status": "BLOCKED",
        "execution_mode": "SANDBOX_ONLY",
        "production_execution": False,
        "human_approval_required": True,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    if action not in allowed_actions:
        result["reason"] = "Action not allowlisted."
        return result

    if str(severity).upper() not in {"LOW", "MEDIUM"}:
        result["reason"] = "Severity requires human review."
        return result

    if str(risk_level).upper() != "LOW":
        result["reason"] = "Only LOW risk actions are permitted."
        return result

    if tests_passed is not True:
        result["reason"] = "Tests have not passed."
        return result

    try:
        with tempfile.TemporaryDirectory(
            prefix="incident_sandbox_"
        ) as temporary_directory:

            sandbox = Path(temporary_directory)

            state_file = sandbox / "sandbox_state.json"

            state = {
                "worker_status": "RUNNING",
                "cache_status": "PRESENT",
                "connection_attempts": 0
            }

            if action == "retry_connection":
                state["connection_attempts"] += 1

            elif action == "clear_temporary_cache":
                state["cache_status"] = "CLEARED"

            elif action == "restart_worker":
                state["worker_status"] = "RESTARTED"

            state_file.write_text(
                json.dumps(state, indent=4),
                encoding="utf-8"
            )

            result["sandbox_state"] = state
            result["execution_status"] = "SANDBOX_SUCCESS"
            result["reason"] = (
                "Action successfully simulated inside "
                "an isolated temporary workspace."
            )

    except Exception as error:
        result["execution_status"] = "SANDBOX_FAILED"
        result["reason"] = str(error)

    return result



def record_execution_audit(execution_result, incident):
    """Save a safe audit record for sandbox execution."""

    import json
    from pathlib import Path
    from datetime import datetime, timezone

    audit_directory = Path("execution_audit")
    audit_directory.mkdir(exist_ok=True)

    record = {
        "incident": str(incident),
        "action": execution_result.get("action"),
        "execution_status": execution_result.get("execution_status"),
        "execution_mode": execution_result.get("execution_mode"),
        "production_execution": False,
        "human_approval_required": True,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "reason": execution_result.get("reason")
    }

    audit_file = audit_directory / "execution_history.json"

    history = []

    if audit_file.exists():
        history = json.loads(audit_file.read_text(encoding="utf-8"))

    history.append(record)

    audit_file.write_text(
        json.dumps(history, indent=4),
        encoding="utf-8"
    )

    return {
        "audit_status": "RECORDED",
        "audit_file": str(audit_file),
        "records_count": len(history),
        "production_execution": False
    }



def verify_execution_approval(approval_request):
    """Verify explicit human approval without enabling production access."""

    status = str(
        approval_request.get("approval_status", "PENDING")
    ).upper()

    approved_by = approval_request.get("approved_by")

    result = {
        "approval_verified": False,
        "execution_allowed": False,
        "production_execution": False,
        "execution_mode": "SANDBOX_ONLY",
        "human_approval_required": True
    }

    if status != "APPROVED":
        result["reason"] = "Human approval is missing or rejected."
        return result

    if not isinstance(approved_by, str) or not approved_by.strip():
        result["reason"] = "Approver identity is missing."
        return result

    result["approval_verified"] = True
    result["execution_allowed"] = True
    result["reason"] = (
        "Approval verified. Sandbox execution only; "
        "production execution remains disabled."
    )

    return result



def execute_approved_sandbox_action(
    action,
    severity,
    risk_level,
    tests_passed,
    approval_request,
    incident
):
    """Require verified human approval before sandbox execution."""

    approval = verify_execution_approval(approval_request)

    if not approval["approval_verified"]:
        result = {
            "action": action,
            "execution_status": "BLOCKED",
            "execution_mode": "SANDBOX_ONLY",
            "production_execution": False,
            "reason": approval["reason"]
        }
    else:
        result = execute_sandbox_action(
            action=action,
            severity=severity,
            risk_level=risk_level,
            tests_passed=tests_passed
        )

    audit = record_execution_audit(result, incident)

    result["approval_verified"] = approval["approval_verified"]
    result["audit_status"] = audit["audit_status"]

    return result



def create_signed_approval(incident_id, action, approved_by, expires_in=300):
    """Create a tamper-evident approval for sandbox testing."""

    import os
    import json
    import hmac
    import hashlib
    import secrets
    import time

    secret = os.environ.get("APPROVAL_SIGNING_SECRET")

    if not secret:
        raise RuntimeError("Approval signing secret is missing.")

    if not isinstance(approved_by, str) or not approved_by.strip():
        raise ValueError("Approver identity is required.")

    payload = {
        "incident_id": str(incident_id),
        "action": str(action),
        "approval_status": "APPROVED",
        "approved_by": approved_by.strip(),
        "issued_at": int(time.time()),
        "expires_at": int(time.time()) + int(expires_in),
        "nonce": secrets.token_hex(16)
    }

    message = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":")
    ).encode()

    signature = hmac.new(
        secret.encode(),
        message,
        hashlib.sha256
    ).hexdigest()

    return {
        "payload": payload,
        "signature": signature
    }


def verify_signed_approval(approval, incident_id, action):
    """Verify signature, expiry and action/incident binding."""

    import os
    import json
    import hmac
    import hashlib
    import time

    secret = os.environ.get("APPROVAL_SIGNING_SECRET")

    result = {
        "approval_verified": False,
        "execution_allowed": False,
        "production_execution": False,
        "execution_mode": "SANDBOX_ONLY"
    }

    if not secret or not isinstance(approval, dict):
        result["reason"] = "Missing signing secret or approval."
        return result

    payload = approval.get("payload")
    signature = approval.get("signature")

    if not isinstance(payload, dict) or not isinstance(signature, str):
        result["reason"] = "Invalid approval structure."
        return result

    message = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":")
    ).encode()

    expected = hmac.new(
        secret.encode(),
        message,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(signature, expected):
        result["reason"] = "Approval signature is invalid."
        return result

    if payload.get("approval_status") != "APPROVED":
        result["reason"] = "Approval is not approved."
        return result

    if payload.get("incident_id") != str(incident_id):
        result["reason"] = "Approval belongs to another incident."
        return result

    if payload.get("action") != str(action):
        result["reason"] = "Approval does not authorize this action."
        return result

    if not payload.get("approved_by"):
        result["reason"] = "Approver identity is missing."
        return result

    if not isinstance(payload.get("expires_at"), int):
        result["reason"] = "Invalid approval expiry."
        return result

    if payload["expires_at"] <= int(time.time()):
        result["reason"] = "Approval has expired."
        return result

    result["approval_verified"] = True
    result["execution_allowed"] = True
    result["reason"] = "Signed approval verified for sandbox execution."

    return result



def execute_signed_approved_action(
    incident_id,
    incident,
    action,
    severity,
    risk_level,
    tests_passed,
    signed_approval
):
    """Execute only after signed approval and policy verification."""

    approval = verify_signed_approval(
        signed_approval,
        incident_id,
        action
    )

    if not approval["approval_verified"]:
        result = {
            "action": action,
            "execution_status": "BLOCKED",
            "execution_mode": "SANDBOX_ONLY",
            "production_execution": False,
            "reason": approval["reason"]
        }

    else:
        policy = evaluate_execution_policy(
            severity=severity,
            risk_level=risk_level,
            repair_tests_passed=tests_passed,
            proposed_action=action
        )

        if policy["decision"] != "AUTO_ELIGIBLE":
            result = {
                "action": action,
                "execution_status": "BLOCKED",
                "execution_mode": "SANDBOX_ONLY",
                "production_execution": False,
                "reason": policy["reason"]
            }

        else:
            result = execute_sandbox_action(
                action=action,
                severity=severity,
                risk_level=risk_level,
                tests_passed=tests_passed
            )

    audit = record_execution_audit(result, incident)

    result["approval_verified"] = approval["approval_verified"]
    result["audit_status"] = audit["audit_status"]
    result["production_execution"] = False

    return result

