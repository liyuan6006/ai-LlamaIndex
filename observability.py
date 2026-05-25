from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor
)

from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (
    OTLPSpanExporter
)

from openinference.instrumentation.llama_index import (
    LlamaIndexInstrumentor
)

from opentelemetry import trace

# TRACE PROVIDER
trace.set_tracer_provider(
    TracerProvider()
)

# EXPORTER
otlp_exporter = OTLPSpanExporter(
    endpoint="http://localhost:4317",
    insecure=True
)

span_processor = BatchSpanProcessor(
    otlp_exporter
)

trace.get_tracer_provider().add_span_processor(
    span_processor
)

# INSTRUMENT LLAMAINDEX
LlamaIndexInstrumentor().instrument()

print("LlamaIndex tracing enabled")