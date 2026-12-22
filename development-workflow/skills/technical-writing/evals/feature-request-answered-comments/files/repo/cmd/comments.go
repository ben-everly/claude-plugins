package cmd

import (
	"fmt"

	"github.com/spf13/cobra"
)

var commentsCmd = &cobra.Command{
	Use:   "comments <pr>",
	Short: "List a pull request's review comments, oldest first",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		cs, err := store.Comments(args[0])
		if err != nil {
			return err
		}
		for _, c := range cs {
			fmt.Printf("#%d %s: %s\n", c.ID, c.Author, c.Body)
		}
		return nil
	},
}

func init() {
	rootCmd.AddCommand(commentsCmd)
}
