# A two-page journal

Run `sh examples/run.sh blog` from the checkout. The [offline client](../../examples/blog.blood.example)
uses one article per page so both the presence and absence of Next are
easy to check. Change the article titles or bodies to try literal markup.

`shell` owns the document head, shared navigation and main region.
`listing` borrows the posts and takes a zero-based page. The first page
links to the next, the last omits pagination, and an empty collection
produces a message. `detail` chooses the title and article by path. A
missing path gives a separate view. An HTTP application would assign
that view a 404 response. These helpers belong to the client.

The test compares each full document. The title appears as `A&amp;B`
and the draft marker stays literal. For a smaller version see
[the personal homepage](../tutorials/first-component.md).
