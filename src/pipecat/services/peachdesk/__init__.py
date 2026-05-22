#
# Copyright (c) 2024–2025, Daily
#
# SPDX-License-Identifier: BSD 2-Clause License
#

"""Peachdesk unified AI services for Pipecat.

This module provides unified access to various AI services through a single
Peachdesk API endpoint, abstracting away provider-specific implementations.
"""

from pipecat.services.peachdesk.llm import PeachdeskLLMService
from pipecat.services.peachdesk.stt import PeachdeskSTTService, PeachdeskSTTSettings
from pipecat.services.peachdesk.tts import PeachdeskTTSService, PeachdeskTTSSettings

__all__ = [
    "PeachdeskLLMService",
    "PeachdeskSTTService",
    "PeachdeskSTTSettings",
    "PeachdeskTTSService",
    "PeachdeskTTSSettings",
]
