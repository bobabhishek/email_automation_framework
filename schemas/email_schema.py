"""
#1 Email schema definition
#2 Acts as a strict contract between LLM and application
#3 Prevents malformed or incomplete email content
"""

EMAIL_SCHEMA = {
    "type": "object",

    #4 Required top-level fields
    "required": [
        "subject",
        "preheader",
        "greeting",
        "body_paragraphs",
        "cta",
        "signature"
    ],

    "properties": {
        #5 Email subject line
        "subject": {
            "type": "string",
            "minLength": 1,
            "maxLength": 78
        },

        #6 Preheader text for inbox preview
        "preheader": {
            "type": "string",
            "minLength": 1,
            "maxLength": 150
        },

        #7 Greeting line
        "greeting": {
            "type": "string"
        },

        #8 Main email body (multiple paragraphs allowed)
        "body_paragraphs": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "string"
            }
        },

        #9 Call-to-action block
        "cta": {
            "type": "object",
            "required": ["text", "url"],
            "properties": {
                "text": {
                    "type": "string"
                },
                "url": {
                    "type": "string",
                    "pattern": "^https?://"
                }
            }
        },

        #10 Email signature
        "signature": {
            "type": "string"
        }
    }
}
