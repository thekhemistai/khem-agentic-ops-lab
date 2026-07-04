import unittest

from src.lead_triage import Lead, classify_request, classify_urgency, triage_lead


class LeadTriageTests(unittest.TestCase):
    def test_locked_out_today_is_high_urgency(self):
        lead = Lead(
            name="Jordan",
            channel="website",
            location="Gilbert, AZ",
            timeframe="today",
            message="Locked out of my house and need help.",
        )

        result = triage_lead(lead)

        self.assertEqual(result.urgency, "high")
        self.assertIn("Call or text back immediately", result.next_action)
        self.assertIn("are you safe", result.draft_reply)

    def test_estimate_request_is_classified(self):
        lead = Lead(
            name="Maya",
            channel="email",
            location="Mesa, AZ",
            timeframe="this week",
            message="Can you send an estimate to rekey three doors?",
        )

        self.assertEqual(classify_request(lead), "estimate request")
        self.assertEqual(classify_urgency(lead), "medium")

    def test_install_consultation_prompts_for_details(self):
        lead = Lead(
            name="Chris",
            channel="text",
            location="Chandler, AZ",
            timeframe="not urgent",
            message="Do you install smart locks?",
        )

        result = triage_lead(lead)

        self.assertEqual(result.request_type, "install consultation")
        self.assertIn("lock model", result.next_action)
        self.assertIn("Human review required", result.review_note)


if __name__ == "__main__":
    unittest.main()

