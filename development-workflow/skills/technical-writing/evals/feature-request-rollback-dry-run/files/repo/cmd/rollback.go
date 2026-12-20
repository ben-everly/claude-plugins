package cmd

import (
	"fmt"

	"github.com/spf13/cobra"
)

var rollbackCmd = &cobra.Command{
	Use:   "rollback <service>",
	Short: "Roll a service back to its previous release",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		svc := args[0]
		prev, err := releases.Previous(svc)
		if err != nil {
			return err
		}
		if err := migrations.Down(svc, prev.SchemaVersion); err != nil {
			return err
		}
		if err := deploy.Release(svc, prev); err != nil {
			return err
		}
		fmt.Printf("rolled %s back to %s\n", svc, prev.Tag)
		return nil
	},
}

func init() {
	rootCmd.AddCommand(rollbackCmd)
}
