class ExpertSystem:
    def __init__(self, question, yes, no):
        self.question = question
        self.yes_node = yes
        self.no_node = no

    def print_class_hierarchy(self):
        if isinstance(self.yes_node, ExpertSystem):
            yes_node = self.yes_node.print_class_hierarchy()
        else:
            yes_node = f'"{self.yes_node}"'

        if isinstance(self.no_node, ExpertSystem):
            no_node = self.no_node.print_class_hierarchy()
        else:
            no_node = f'"{self.no_node}"'

        return f"""{type(self).__name__}("{self.question}", {yes_node}, {no_node})"""
