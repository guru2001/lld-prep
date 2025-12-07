import time
import uuid

# ---------------- Span Class ----------------
class Span:
    def __init__(self, name, parent=None):
        self.span_id = str(uuid.uuid4())
        self.name = name
        self.parent = parent      # parent span object
        self.children = []        # list of child spans
        self.start_time = time.time()
        self.end_time = None

    def finish(self):
        self.end_time = time.time()

    def duration(self):
        if self.end_time:
            return self.end_time - self.start_time
        return None

# ---------------- Trace Class ----------------
class Trace:
    def __init__(self, name):
        self.trace_id = str(uuid.uuid4())
        self.name = name
        self.root_spans = []  # list of spans without parents

    def add_span(self, span):
        if span.parent is None:
            self.root_spans.append(span)

    def print_trace(self):
        def print_span(span, level=0):
            duration = span.duration() or 0
            print("  " * level + f"{span.name} ({duration:.4f}s)")
            for child in span.children:
                print_span(child, level + 1)

        for root in self.root_spans:
            print_span(root)

# ---------------- Tracer Helper Class ----------------
class Tracer:
    def __init__(self):
        self.traces = {}  # trace_id -> Trace object

    def start_trace(self, name):
        trace = Trace(name)
        self.traces[trace.trace_id] = trace
        return trace

    def start_span(self, trace, name, parent=None):
        span = Span(name, parent)
        if parent:
            parent.children.append(span)
        else:
            trace.add_span(span)
        return span

    def finish_span(self, span):
        span.finish()

    def print_trace(self, trace):
        trace.print_trace()


# ---------------- Example Usage ----------------
if __name__ == "__main__":
    tracer = Tracer()

    # Start a trace
    trace = tracer.start_trace("Checkout Request")

    # Root span
    root_span = tracer.start_span(trace, "Frontend Request")

    # Child spans
    cart_span = tracer.start_span(trace, "Cart Service", parent=root_span)
    payment_span = tracer.start_span(trace, "Payment Service", parent=root_span)

    # Simulate some processing time
    time.sleep(0.01)
    tracer.finish_span(cart_span)
    time.sleep(0.02)
    tracer.finish_span(payment_span)
    tracer.finish_span(root_span)

    # Print the trace
    tracer.print_trace(trace)
