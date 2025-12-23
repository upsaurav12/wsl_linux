package main

import (
	"testing"

	"github.com/stretchr/testify/assert"
)

func TestAdd(t *testing.T) {
	tests := []struct {
		name string
		a    int
		b    int
		c    int
	}{
		{
			name: "adding two numbers a and b",
			a:    10,
			b:    20,
			c:    30,
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			result := Add(test.a, test.b)
			assert.Equal(t, test.c, result)
		})
	}
}
