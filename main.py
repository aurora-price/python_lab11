from mindmap_leaf import MindMapLeaf
from mindmap_composite import MindMapComposite

def main():
    if __name__ == "__main__":
        # Root of the mindmap
        root = MindMapComposite( "This Class", "circle" )

        professor = MindMapComposite( "Professor", "oval" )
        professor.add( MindMapLeaf( "Helpful", "plain" ) )
        professor.add( MindMapLeaf( "Kind", "plain" ) )
        professor.add( MindMapLeaf( "Organized", "plain" ) )
        professor.add( MindMapLeaf( "Enthusiastic", "plain" ) )
        root.add( professor )

        the_lectures = MindMapComposite( "The Lectures", "square" )
        the_lectures.add( MindMapLeaf( "Super Useful", "plain" ) )
        the_lectures.add( MindMapLeaf( "Fun to Listen to", "plain" ) )
        the_lectures.add( MindMapLeaf( "Detailed", "plain" ) )
        root.add( the_lectures )

        classmates = MindMapComposite( "Classmates", "cloud" )
        classmates.add( MindMapLeaf( "Fun to Interact with", "plain" ) )
        classmates.add( MindMapLeaf( "Different Point of Views", "plain" ) )
        classmates.add( MindMapLeaf( "Knowledgeable", "plain" ) )
        root.add( classmates )

        future_classes = MindMapComposite("Future Classes", "hexagon")
        future_classes.add(MindMapLeaf("Interested in", "plain"))
        future_classes.add(MindMapLeaf("Looking Forward to", "plain"))
        root.add( future_classes )

        would_take_again = MindMapComposite("Would Take Again!", "bang")
        root.add( would_take_again )

        enjoyable = MindMapComposite( "Enjoyable!", "bang" )
        root.add( enjoyable )

        fun_experience = MindMapComposite( "Fun Experience!", "bang" )
        root.add( fun_experience )

        root.display()


if __name__ == "__main__":
    main()