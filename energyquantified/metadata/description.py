

class CurveDescription:
    """
    A description of a curve. It has information on the data source and
    additional notes where applicable.
    """

    def __init__(self, source, notes):
        #: The data source
        self.source = source
        #: Additional notes about the curve or the source
        self.notes = notes

    def __str__(self):
        return f"<CurveDescription: source={self.source}>"

    def __repr__(self):
        return (
            f"<CurveDescription: source={self.source}, "
            f"notes=\"{self.notes}\">"
        )
